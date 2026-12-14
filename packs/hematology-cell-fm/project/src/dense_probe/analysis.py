"""Paired cluster bootstrap. Never resample a model, a crop, or a seed independently of its pair."""
from .common import *
import warnings
from functools import lru_cache

def tasks(mode):
    for ds in C['tasks'][mode]:
        yield ds,ds,0
    for ds,dests in C['transfer'][mode].items():
        for target in dests:
            for n in ([0,1,5] if mode=='crop' else [0]):
                yield ds,target,n

def as_float(v):
    return round(float(v),6) if np.isfinite(v) else None

@lru_cache(None)
def data(ds):return read(CACHE/(base(ds)+'.json'))
@lru_cache(None)
def selected(ds,part):return [r for r in data(ds) if r['split']==part]

def units(ds):
    return dict(bm='patient',seg='parent_field',rb='acquisition_prefix',uni='release_candidate').get(base(ds),'image_group')

def status(name,ds):
    fam=name.split('-')[0]
    ds=base(ds)
    if fam=='DinoBloom' and ds=='wb':return 'Held-out'
    if ds=='rb' and fam in ['DinoBloom','RedDino']:return 'Seen'
    if fam=='DinoBloom' and ds in ('ssl1','ssl2'):return 'Seen*'
    return 'Unknown'

def burden(r,ds):
    y={int(k):v for k,v in r['counts'].items()}
    ignored=([7,255] if ds=='bm6' else [255])
    den=sum(v for k,v in y.items() if k not in ignored)
    fg=sum(v for k,v in y.items() if k not in ignored and (k in (1,2,5) if ds=='wb' else k>0))
    return fg/max(1,den),r['objects']

def ratio(a,b):
    return np.divide(a,b,out=np.full(a.shape,np.nan),where=b!=0)
def avg(x,axis=-1):
    n=np.isfinite(x).sum(axis=axis)
    return ratio(np.nansum(x,axis=axis),n)
def metrics(a):
    i,p,y,bp,by,p2,r2,p4,r4=np.moveaxis(a.astype('float64',copy=False),-1,0)
    iou=ratio(i,p+y-i);dice=ratio(2*i,p+y)
    def bf(pm,rm):
        den=pm*by+rm*bp
        return np.where(bp+by==0,np.nan,2*pm*rm/np.where(den==0,1,den))
    return 100*np.concatenate((np.stack([avg(iou),avg(dice),avg(bf(p2,r2)),avg(bf(p4,r4))],-1),iou),-1)

@lru_cache(maxsize=2)
def partition(dst):
    rr=selected(dst,'test')
    groups,index=np.unique([r['group'] for r in rr],return_inverse=True)
    weights=np.array([r['weight'] for r in rr])
    g=len(groups)
    rng=np.random.default_rng(int(key((base(dst),C['split_seed'],'paired'))[:15],16))
    samples=np.empty((C['bootstrap'],g),dtype='float64')
    for row in samples:row[:]=np.bincount(rng.integers(g,size=g),minlength=g)
    return index,weights,samples

def aggregate(dst,raw):
    idx,weight,samples=partition(dst)
    assert raw.shape[1]==len(idx)
    weighted=raw*weight[None,:,None,None]
    by=np.zeros((samples.shape[1],len(raw),*raw.shape[2:]))
    np.add.at(by,idx,weighted.transpose(1,0,2,3))
    point=metrics(by.sum(0))
    drawn=(samples@by.reshape(len(by),-1)).reshape(len(samples),*by.shape[1:])
    boots=avg(metrics(drawn),1)
    return point,boots,weighted

def estimates(desc,labels,point,boot):
    result=dict(desc)
    with warnings.catch_warnings():
        warnings.simplefilter('ignore',RuntimeWarning)
        mean=np.nanmean(point,0)
        sd=np.nanstd(point,0,ddof=1)
        ci=np.nanpercentile(boot,[2.5,97.5],axis=0)
    for j,label in enumerate(labels):
        for s,v in zip(['','_sd','_lo','_hi'],[mean[j],sd[j],*ci[:,j]]):
            result[label+s]=as_float(v)
    return result

@lru_cache(None)
def strata(src,dst):
    t=np.array([burden(r,src) for r in selected(src,'train')])
    q=np.array([burden(r,dst) for r in selected(dst,'test')])
    values=[]
    for j,what in enumerate(['area','objects']):
        if t[:,j].min()==t[:,j].max():continue
        cuts=np.quantile(t[:,j],[1/3,2/3])
        bins=np.searchsorted(cuts,q[:,j],side='left')
        for b in range(3):
            ok=bins==b
            if not ok.any():continue
            values.append((dict(slice=what,tertile=b+1,cut1=as_float(cuts[0]),cut2=as_float(cuts[1]),images=int(ok.sum())),ok))
    return values

def read_stats(root,model,token,dst,shot):
    with np.load(root/model/f'stats-{token}.npz') as z:
        expected=[i for i,r in enumerate(data(dst)) if r['split']=='test']
        seeds=C['support_seeds'] if shot else C['seeds']
        assert z['ids'].tolist()==expected and z['seeds'].tolist()==seeds
        a=z['stats']
    assert a.shape==(len(seeds),len(expected),len(C['classes'][dst]),9)
    assert (a>=0).all() and (a[...,0]<=np.minimum(a[...,1],a[...,2])).all()
    assert (a[...,5:7]<=a[...,7:]).all() and (a[...,7:]<=a[...,3:5]).all()
    return a

def log_summary(mode,root,models,folder):
    overview=[];diff=[];changes=[];trials=[];slices=[];denoms=[];lrs=[]
    for model in models:
        for f in sorted((root/model).glob('fit-*.json')):
            fit=read(f)
            for x in fit['trials']:
                lrs.append(dict(model=model,src=fit['source'],head=fit['head'],seed=x['seed'],lr=x['lr'],
                                selected=int(fit['chosen']==x['lr']),grid_end=fit['chosen']==max(C['lr']),steps=x['steps'],
                                val_mIoU=as_float(100*x['val']) if 'val' in x else None,
                                first=x['loss_first'],last=x['loss_last'],**{f'CE{j+1}':v for j,v in enumerate(x['loss_window'])}))
    for src,dst,n in tasks(mode):
        seeds=C['support_seeds'] if n else C['seeds']
        index,wt,samples=partition(dst)
        main={}
        for kind in (C['layers'] if mode=='depth' else ['last']):
            token=f'{src}-{dst}-{n}-{kind}'
            bg=dict(src=src,dst=dst,shots=n,head=kind)
            counts=dict(n_images=len(wt),n_groups=samples.shape[1],n_seeds=len(seeds),unit=units(dst))
            labels=['mIoU','Dice','BF2','BF4']+['IoU_'+c for c in C['classes'][dst]]
            points={};boot={};truth=None
            for model in models:
                if not (root/model/f'stats-{token}.npz').exists():continue
                raw=read_stats(root,model,token,dst,n)
                if truth is None:truth=raw[0,:,:,2]
                assert (raw[...,2]==truth[None]).all()
                p,b,w=aggregate(dst,raw)
                points[model]=p;boot[model]=b
                meta=dict(**bg,model=model,**counts,train_exposure=status(model,src),target_exposure=status(model,dst))
                info=estimates(meta,labels,p,b)
                if n==0:info['seed17_mIoU']=as_float(p[0,0])
                overview.append(info)
                for i,seed in enumerate(seeds):
                    trials.append(dict(**bg,model=model,seed=seed,**dict(zip(labels,map(as_float,p[i])))))
                    sums=w[i].sum(0)
                    for cls,s in zip(C['classes'][dst],sums):
                        denoms.append(dict(**bg,model=model,seed=seed,cls=cls,gt=s[2],pred=s[1],intersection=s[0],
                                           union=s[1]+s[2]-s[0],gt_edge=s[4],pred_edge=s[3]))
                for key_,subset in strata(src,dst):
                    val=avg(metrics(w[:,subset].sum(1)),0)
                    slices.append(dict(**bg,model=model,**key_,**dict(zip(labels,map(as_float,val)))))
            for size in ['S','B']:
                for domain in ('DinoBloom','RedDino'):
                    for ref in ('DINOv2','DINOv3'):
                        a,c=domain+'-'+size,ref+'-'+size
                        if a not in points or c not in points:continue
                        meta=dict(**bg,model=a,ref=c,**counts)
                        p=points[a]-points[c];b=boot[a]-boot[c]
                        row=estimates(meta,labels,p,b)
                        row['sign']='ahead' if row['mIoU_lo']>0 else 'behind' if row['mIoU_hi']<0 else 'unclear'
                        diff.append(row)
                        if kind=='last':main[a,c]=p,b
                        elif (a,c) in main:
                            p0,b0=main[a,c]
                            changes.append(estimates(meta,labels,p-p0,b-b0))
            log('aggregated',token,len(points))
    assert overview
    for name,rows in [('scores',overview),('paired',diff),('change',changes),('seeds',trials),
                      ('strata',slices),('denominators',denoms),('lr',lrs)]:
        table(folder/(name+'.csv'),rows)
    return overview,diff,changes
