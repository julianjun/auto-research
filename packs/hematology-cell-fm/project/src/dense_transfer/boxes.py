"""COCO single class evaluation, working point and paired resampling."""
from dense_transfer.study import *
import contextlib,io
from functools import lru_cache
def iou(a,b):
    ix=np.maximum(0,np.minimum(a[:,None,2:4],b[:,2:4])-np.maximum(a[:,None,:2],b[:,:2])).prod(-1)
    return ix/np.maximum(1e-10,(a[:,2:4]-a[:,:2]).prod(-1)[:,None]+(b[:,2:4]-b[:,:2]).prod(-1)-ix)
def gt(i):return np.array([g['box'] for g in R[i]['gt']],float).reshape(-1,4)
def match(i,p,thr=.5,center=False):
    g=gt(i);out=np.full(len(p),-1,int)
    if not len(g) or not len(p):return out
    if center:
        a=(p[:,:2]+p[:,2:4])*.5;b=(g[:,:2]+g[:,2:4])*.5
        mat=-np.linalg.norm(a[:,None]-b,axis=-1)/(g[:,2:4]-g[:,:2]).min(-1)
        thr=-thr
    else:mat=iou(p,g)
    for j in np.flatnonzero((mat>=thr).any(1)):
        k=mat[j].argmax()
        if mat[j,k]>=thr:
            out[j]=k;mat[:,k]=-1e8
    return out
def workpoint(pred):
    """Highest confidence cutoff among maximum F1 ties."""
    if sum(len(R[i]['gt']) for i in pred)==0:raise ValueError('no positive support')
    ss=np.concatenate([x[:,4] for x in pred.values()])
    if len(ss)==0:return 1.
    hit=np.concatenate([match(i,x)>=0 for i,x in pred.items()])
    j=np.argsort(-ss,kind='stable')
    ends=np.r_[ss[j[:-1]]!=ss[j[1:]],True]
    f1=2*hit[j].cumsum()/(1+np.arange(len(j))+sum(len(R[i]['gt']) for i in pred))
    return float(ss[j[np.argmax(f1*ends)]])
def operating(pred,t,details=False):
    rows=[];targets=[]
    for i,p in pred.items():
        r=R[i];p=p[p[:,4]>=t];mat=match(i,p);tp=(mat>=0).sum()
        g=gt(i);n=len(g);centers=[(match(i,p,v,True)>=0).sum() for v in [.1,.25,.5]]
        rows.append([n,tp,len(p)-tp,int(n==0),len(p)*int(n==0),*centers])
        if details:
            for j,a in enumerate(r['gt']):
                z=np.where(mat==j)[0]
                targets.append(dict(idx=i,ann=a['ann'],cell=a.get('cell'),hit=len(z)>0,box=p[z[0]].tolist() if len(z) else None))
    a=np.array(rows)
    n,tp,extra,blank,num,c1,c2,c5=map(int,a.sum(0))
    out=dict(threshold=t,fields=len(rows),targets=n,hits=tp,recall=tp/max(n,1),unmatched_per_field=extra/len(rows),
             blank_fields=blank,blank_preds=num,per_blank=num/blank if blank else None,center10=c1/max(n,1),center25=c2/max(n,1),center50=c5/max(n,1))
    if details:return out,a,targets
    return out
def xywh(box):
    x,y,u,v=map(float,box[:4]);return [x,y,u-x,v-y]
def coco(pred,limit=100):
    from pycocotools.coco import COCO
    from pycocotools.cocoeval import COCOeval
    with contextlib.redirect_stdout(io.StringIO()):
        obj=COCO();anns=[];dets=[]
        for i,p in pred.items():
            for g in R[i]['gt']:
                b=xywh(g['box']);anns.append(dict(image_id=int(i),category_id=1,id=len(anns)+1,bbox=b,area=b[2]*b[3],iscrowd=0))
            for b in p[:limit]:
                dets.append(dict(image_id=int(i),category_id=1,bbox=xywh(b),score=float(b[4])))
        if not dets:return dict(ap=0.,ap50=0.,ap75=0.)
        obj.dataset=dict(info={},images=[dict(id=int(i),height=R[i]['h'],width=R[i]['w']) for i in pred],annotations=anns,categories=[dict(id=1,name='plasma')])
        obj.createIndex()
        ev=COCOeval(obj,obj.loadRes(dets),'bbox');ev.params.maxDets=[1,10,limit]
        ev.evaluate();ev.accumulate()
        pr=ev.eval['precision'][:,:,0,0,-1]
        return dict(ap=pr.mean(),ap50=pr[0].mean(),ap75=pr[5].mean())
def ragged(pred,limit):
    # Uncrowded single-class boxes. Sorting and ties are stable by image index as in COCOeval.
    ids=sorted(pred)
    ss=[];gi=[];hit=[];ng=Counter();groups=sorted({R[i]['group'] for i in ids})
    for i in ids:
        p=pred[i][:limit];k=groups.index(R[i]['group'])
        ng[k]+=len(R[i]['gt']);gi.extend([k]*len(p));ss.extend(p[:,4])
        h=np.zeros((len(p),10),bool)
        if len(R[i]['gt']) and len(p):
            m=iou(p,gt(i));best=m.max(1)
            for j,t in enumerate(np.linspace(.5,.95,10)):
                seen=set()
                for r in np.where(best>=t)[0]:
                    a=m[r];k0=a.argmax()
                    if k0 in seen:
                        a=a.copy();a[list(seen)]=0;k0=a.argmax()
                    if a[k0]>=t:h[r,j]=True;seen.add(k0)
        hit.append(h)
    order=np.argsort(-np.asarray(ss),kind='stable')
    return np.array([ng[i] for i in range(len(groups))]),np.asarray(gi,int)[order],np.concatenate(hit)[order]
def fastap(pred,boot=False,limit=100):
    """Group multiplicities duplicate within-image matches; duplicate fields have distinct identity.
    Precision envelope only needs to be evaluated at true positive ranks."""
    ng,gi,hit=ragged(pred,limit)
    mult=np.ones((1,len(ng)),np.float64)
    if boot:mult=np.vstack([mult,bootmatrix(len(ng))])
    total=mult@ng
    out=np.zeros((len(total),10))
    for j in range(10):
        idx=np.flatnonzero(hit[:,j])
        if not len(idx):continue
        prior=np.stack([np.bincount(a,minlength=len(ng)) for a in np.split(gi[:idx[-1]+1],idx[:-1]+1)]).cumsum(0)
        rank=mult@prior.T
        weight=mult[:,gi[idx]];hits=weight.cumsum(1)
        p=(hits/np.maximum(rank,1))*(weight>0)
        p=np.maximum.accumulate(p[:,::-1],axis=1)[:,::-1]
        # Exact COCO 101 recall levels. Missing recall contributes zero.
        recall=hits/np.maximum(1,total[:,None])
        cut=np.searchsorted(np.linspace(0,1,101),recall,side='right')
        valid=np.diff(cut,axis=1,prepend=0)
        out[:,j]=(valid*p).sum(1)/101
    main=dict(ap=out[0].mean(),ap50=out[0,0],ap75=out[0,5])
    return (main,out[1:].mean(1)) if boot else main
def storeboxes(path,p):
    np.savez(path,ids=np.array(list(p)),n=np.array([len(a) for a in p.values()]),pred=np.concatenate(list(p.values())))
def readboxes(path):
    z=np.load(path);return dict(zip(map(int,z['ids']),np.split(z['pred'],z['n'].cumsum()[:-1])))
