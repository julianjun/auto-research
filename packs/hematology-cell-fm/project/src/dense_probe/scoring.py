from .common import *
from concurrent.futures import ThreadPoolExecutor
import ctypes as ct
import torch

lib=ct.CDLL(str((ROOT/'pixels.so').resolve()))
lib.score.argtypes=[ct.c_void_p]*8+[ct.c_int]*7
def native(z,y,meta,maxpix,patch,k,full=True,return_pred=False):
    assert z.dtype==torch.float32 and y.dtype==torch.uint8 and meta.dtype==torch.int64
    b,c,g,_=z.shape
    assert 1<=k<=6 and (c==k+1 or (k==1 and c==3))
    z=z.contiguous()
    p=torch.empty_like(y)
    ey,ep=(torch.empty_like(y),torch.empty_like(y)) if full else (p,p)
    out=torch.zeros(b,k,9,device='cuda',dtype=torch.int32)
    args=[z,y,p,ey,ep,meta,out]
    assert all(x.is_contiguous() and x.is_cuda for x in args)
    err=lib.score(torch.cuda.current_stream().cuda_stream,*(x.data_ptr() for x in args),
                  b,g,patch,c,k,min(1024,math.ceil(maxpix/256)),int(full))
    if err:raise RuntimeError(f'CUDA score error {err}')
    return (out,p) if return_pred else out

def pack(ys,n):
    count=sum(y.size for y in ys)
    y=np.empty(count,'u1');meta=[];offset=0
    for x in ys:
        meta.append([offset,*x.shape,*dims(*x.shape,n)])
        y[offset:offset+x.size]=x.ravel()
        offset+=x.size
    return y,np.array(meta,'int64'),max(x.size for x in ys)

class Scores:
    def __init__(self,images,ds,ids,patch,full):
        self.ids=ids;self.ds=ds;self.patch=patch;self.full=full
        self.k=len(C['classes'][ds])
        self.chunks=[]
        self.weights=np.array([images.rows[i]['weight'] for i in ids])
        chunks=[[]];size=0
        for i in ids:
            r=images.rows[i];p=r['h']*r['w']
            if size+p>260000000:chunks.append([]);size=0
            chunks[-1].append(i);size+=p
        self.area=[]
        with ThreadPoolExecutor(8) as pool:
            for sub in chunks:
                ys=list(pool.map(lambda j:label(images.get(j,True),ds),sub))
                a,m,mx=pack(ys,patch*grid(ds))
                assert all(int(y.max())<=self.k or 255 in y for y in ys)
                self.chunks.append((torch.from_numpy(a).cuda(),torch.from_numpy(m).cuda(),mx))
                del ys,a
    def __call__(self,z):
        offset=0
        out=[]
        for y,meta,mx in self.chunks:
            out.append(native(z[offset:offset+len(meta)],y,meta,mx,self.patch,self.k,self.full))
            offset+=len(meta)
        assert len(z)==offset
        return torch.cat(out).cpu().numpy()
    def miou(self,z):
        a=self(z)
        inter,npred,ntarget=(a[:,:,:3]*self.weights[:,None,None]).sum(0).T
        return float(np.nanmean(inter/np.maximum(1.e-16,npred+ntarget-inter),where=(npred+ntarget)>0))
