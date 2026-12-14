"""Descriptive counterchecks of fixed T017 endpoints. No new head or threshold fit."""
from transfer.results import *
import io,zipfile
from PIL import Image

def check_mf():
    rows=manifest('mf')
    z=zipfile.ZipFile(io.BytesIO((DATA/'multi_focus_wbc/raw/multi-focus-wbc-dataset.zip').read_bytes()))
    labs={r['img_num']:r['label'] for r in csv.DictReader(io.StringIO(z.read('multi-focus-wbc-dataset/labels.csv').decode()))}
    known=['basophil','eosinophil','lymphocyte','monocyte','seg_neutrophil','band_neutrophil']
    lab=labels(rows)
    assert len(rows)==sum(v in known for v in labs.values())
    assert all(lab[i]==min(4,known.index(labs[r['name']])) for i,r in enumerate(rows))
    # Re-read a fixed sample of each true label directly from the original zip.
    x=np.load(OUT/'mf.npy',mmap_mode='r')
    scores=np.load(OUT/'laplacian.npy')
    count=0
    for c in range(5):
        ids=np.where(lab==c)[0]
        for i in ids[np.linspace(0,len(ids)-1,50,dtype=int)]:
            r=rows[i]
            assert scores[i].argmax()==int(r['best'])
            p=Image.open(io.BytesIO(z.read('multi-focus-wbc-dataset/'+r['name']+'_'+r['best']+'.jpg'))).convert('RGB')
            assert hashlib.sha256(p.tobytes()).hexdigest()==r['sha']
            np.testing.assert_array_equal(x[i],np.asarray(p.resize((224,224),Image.Resampling.BICUBIC)))
            count+=1
    print('MF original labels checked',len(lab),'direct pixel matches',count)
    return count

def comp(ds):
    rows=manifest(ds);g=group_index(col(rows,'group')); y=labels(rows); n=int(g.max())+1
    split=col(rows,'raw')
    strata=[np.where(split==s)[0] for s in np.unique(split)]
    methods={};sw=[]
    for m in C['models']:
        d=get(ds,m);lr=d[main(m)].argmax(1);near=d['nn']
        for v in ([main(m),'unweighted','nn','12.mean','12.concat'] if m in VIT else ['pre','unweighted','nn']):
            methods[m,v]=d[v].argmax(1) if v!='nn' else near
        for a,b in [(2,4),(4,2),(2,0),(2,3)]:
            sw.append(dict(dataset=ds,model=m,truth=CL[a],error=CL[b],n=int((y==a).sum()),
                lr_errors=int(((y==a)&(lr==b)).sum()),nn_errors=int(((y==a)&(near==b)).sum()),
                recovered=int(((y==a)&(lr==b)&(near==a)).sum()),introduced=int(((y==a)&(lr==a)&(near==b)).sum()),
                persistent=int(((y==a)&(lr==b)&(near==b)).sum())))
    if ds=='cy':return [],[],sw
    methods_order=list(methods)
    allp=np.stack(list(methods.values()))
    true=np.bincount(5*g+y,minlength=n*5).reshape(n,1,5)
    def impact(ix):
        counts=np.stack([np.bincount(5*g+z[ix],minlength=n*5).reshape(n,5) for z in allp],axis=1)
        return np.abs(counts-true)/(2*true.sum(2)[:,:,None])
    obs=impact(np.arange(len(y)))
    rng=np.random.default_rng(C['seed']);expected=np.zeros_like(obs)
    for _ in range(C['permute']):
        ix=np.empty(len(y),int)
        for u in strata:ix[u]=rng.permutation(u)
        expected+=impact(ix)/C['permute']
    extra=obs-expected
    boot=group_means_ci(extra.sum(2))
    primary=np.load(OUT/f'composition-{ds}.npz')
    stats=[];parts=[]
    for j,(m,v) in enumerate(methods):
        i=methods_order.index((m,main(m)))
        if i==j:
            np.testing.assert_allclose(primary['observed'][:,C['models'].index(m)],obs[:,i,:].sum(1),atol=1e-12)
            np.testing.assert_allclose(primary['expected'][:,C['models'].index(m)],expected[:,i,:].sum(1),atol=1e-12)
        st=extra[:,j].sum(1)
        stats.append(dict(dataset=ds,model=m,readout=v,tv=obs[:,j].sum(1).mean(),null_tv=expected[:,j].sum(1).mean(),
                          excess=st.mean(),**notation(boot[:,j]),delta_excess=st.mean()-extra[:,i].sum(1).mean(),
                          dl=ci(boot[:,j]-boot[:,i])[0],dh=ci(boot[:,j]-boot[:,i])[1]))
        for k in range(5):
            parts.append(dict(dataset=ds,model=m,readout=v,cell=CL[k],observed=obs[:,j,k].mean(),expected=expected[:,j,k].mean(),excess=extra[:,j,k].mean()))
    return stats,parts,sw

def standardized(ds):
    rows=manifest(ds);y=labels(rows);g=group_index(col(rows,'group'))
    x=np.array([float(r['offset'] or 'nan') for r in rows])
    a=np.array([float(r['area'] or 'nan') for r in rows])
    lo=x<C['geometry_offset'][1];hi=x>=C['geometry_offset'][2]
    area=np.digitize(a,C['geometry_area'])
    preds=[]
    for m in C['models']:
        d=get(ds,m)
        preds.append(d[main(m)].argmax(1))
    correct=np.stack(preds,1)==y[:,None]
    out=[]
    for test,z in [('class',y),('class-and-area',y*10+area)]:
        masks=[];ws=[]
        for c in np.unique(z):
            left=lo&(z==c);right=hi&(z==c)
            if min(len(set(g[left])),len(set(g[right])))<5:continue
            masks.extend([left,right]);ws.append(right.sum())
        # Weight both tails by the class/size distribution among comparable off-centre cells.
        mix=np.array(ws)/sum(ws)
        cells=np.column_stack([np.ones(len(y)),correct])
        counts=np.stack([sums(g,mask[:,None]*cells) for mask in masks],axis=1)
        def calc(totals):
            r=totals[:,:,1:]/totals[:,:,:1]
            return (mix[None,:,None]*(r[:,1::2,:]-r[:,::2,:])).sum(1)
        point=calc(counts.sum(0,keepdims=True))[0]
        pattern,num=np.unique(counts.reshape(len(counts),-1),axis=0,return_counts=True)
        rng=np.random.default_rng(C['seed']);samples=[];n=0
        while n<C['bootstrap']:
            w=rng.multinomial(len(g) if len(g)==len(counts) else len(counts),num/num.sum(),size=min(512,C['bootstrap']-n))
            totals=(w@pattern).reshape(len(w),len(masks),6)
            valid=(totals[:,:,0]>0).all(axis=1)
            samples.append(calc(totals[valid]));n+=int(valid.sum())
        boot=np.concatenate(samples)
        for j,m in enumerate(C['models']):
            out.append(dict(dataset=ds,model=m,adjust=test,low=sum(x.sum() for x in masks[::2]),
                high=sum(ws),excluded_high=int(hi.sum()-sum(ws)),strata=len(ws),change=point[j],**notation(boot[:,j]),
                delta_vs_dino=point[j]-point[2],delta_lo=ci(boot[:,j]-boot[:,2])[0],delta_hi=ci(boot[:,j]-boot[:,2])[1]))
    return out

if __name__=='__main__':
    logconfig()
    with ProcessPoolExecutor(8) as pool:
        qc=pool.submit(check_mf)
        geo=[pool.submit(standardized,d) for d in ['cy','mf']]
        data=list(pool.map(comp,C['external']))
        for j,name in enumerate(['readout-tv','tv-components','ly-switch']):
            table(OUT/(name+'.csv'),[row for r in data for row in r[j]])
        table(OUT/'geometry-standardized.csv',[row for f in geo for row in f.result()])
        metrics(verified_pixels=qc.result(),readout_tv=len(data[0][0])*3)

