"""Read-only, label-free development set diagnostics. Group round robin before sampling."""
from .common import *
from concurrent.futures import ThreadPoolExecutor
from functools import lru_cache

@lru_cache(32)
def distances(g,n,a,b,t,l):
    r,c=np.mgrid[0:g,0:g]
    p=n//g
    # No padded pixels in these complete patches.
    m=((r*p>=t)&((r+1)*p<=t+a)&(c*p>=l)&((c+1)*p<=l+b)).ravel()
    r=r.ravel()[m];c=c.ravel()[m]
    d2=(r[:,None]-r)**2+(c[:,None]-c)**2
    return m,np.triu(d2==1),np.triu(d2>=(g/2)**2)
def describe(ds,i,k,x,norm,bounds):
    g=x.shape[0]
    a,b,t,l=bounds
    mask,near,far=distances(g,max(a,b),a,b,t,l)
    x=x.reshape(g*g,-1)[mask]
    norm=norm[mask]
    normmed=np.median(norm)
    rec=dict(dataset=ds,image_index=i,block=k,tokens=int(mask.sum()),
             frac_gt_3x=float((norm>3*normmed).mean()),p99_over_med=float(np.quantile(norm,.99)/max(1.e-12,normmed)))
    unit=x/np.maximum(np.linalg.norm(x,axis=1,keepdims=True),1.e-12)
    sim=unit@unit.T
    for group,mm in [('near',near),('far',far)]:
        for q,v in zip([25,50,75],np.quantile(sim[mm],[.25,.5,.75])):
            rec[f'{group}_p{q}']=float(v)
    # Use double precision for spectral statistics only, after FP32 feature extraction.
    x=x.astype(np.float64);x-=x.mean(0,keepdims=True)
    gram=x.T@x if x.shape[1]<=x.shape[0] else x@x.T
    sv=np.sqrt(np.maximum(np.linalg.eigvalsh(gram),0))
    sv=sv[sv>0]
    rec['zero_spectrum']=int(not sv.size)
    probs=sv/sv.sum() if sv.size else sv
    rec['effective_rank']=float(np.exp(-np.dot(probs,np.log(probs)))) if sv.size else None
    return rec

class Diagnostics:
    def __init__(self,images,ids,records):
        self.ds=images.ds;self.records=records
        groups=defaultdict(list)
        for i in ids:groups[images.rows[i]['group']].append(i)
        order=sorted(groups,key=lambda g:key((self.ds,C['split_seed'],g)))
        for g in groups:groups[g].sort(key=lambda i:key((i,C['split_seed'])))
        pick=[]
        while len(pick)<min(64,len(ids)):
            for g in order:
                if groups[g]:pick.append(groups[g].pop())
        self.chosen=set(pick[:64])
        self.pool=ThreadPoolExecutor(5)
        self.work=[]
    def __call__(self,ids,out,raw,bounds):
        sel=[j for j,i in enumerate(ids) if i in self.chosen]
        if not sel:return
        for k in out:
            z=out[k][sel].cpu().numpy()
            norm=raw[k][sel].norm(dim=-1).cpu().numpy()
            for q,j in enumerate(sel):
                self.work.append(self.pool.submit(describe,self.ds,ids[j],k,z[q],norm[q],bounds[j]))
        if len(self.work)==len(self.chosen)*len(out):
            self.records.extend(f.result() for f in self.work)
            self.pool.shutdown()
