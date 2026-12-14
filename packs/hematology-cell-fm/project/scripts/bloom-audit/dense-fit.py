"""Fit center and area-fraction logits on all training grids. Never see shifted inputs here."""
from bloom_audit.spatial import *
from dense_transfer.features import FeatureGrid
from concurrent.futures import ThreadPoolExecutor
from scipy.optimize import minimize
import torch
import torch.nn.functional as F
note();name=sys.argv[1];start=time.time();continuation='continue' in sys.argv
rows=load('bm.json');z=archive()
Y=np.load(W/'targets.npy')
tr=np.array([i for i,r in enumerate(rows) if r['split']=='train'])
dev=np.array([i for i,r in enumerate(rows) if r['split']=='val'])
enc=FeatureGrid(name)
@torch.no_grad()
def fit(X,y,c,init):
    pos=float(y.mean())
    a=y*(.5/pos);b=(1-y)*(.5/(1-pos));combined=a+b
    def objective(w):
        q=torch.as_tensor(w,dtype=torch.float32,device='cuda')
        t=X@q[:-1]+q[-1]
        loss=(combined*F.softplus(t)-a*t).sum(dtype=torch.float64)
        residual=t.sigmoid()*combined-a
        grad=torch.cat((X.T@residual,residual.sum().reshape(1))).cpu().numpy().astype(float)
        grad[:-1]+=w[:-1]/c
        return (float(loss)+.5*w[:-1]@w[:-1]/c)/len(y),grad/len(y)
    res=minimize(objective,init,jac=True,method='L-BFGS-B',options=dict(maxiter=1200 if continuation else 140,ftol=1e-8,gtol=1e-5))
    print(name,c,pos,res.fun,res.nit,res.message,np.max(abs(res.jac)))
    assert np.isfinite(res.fun)
    return res.x
def get(i):
    x,g=rawbm(z,rows[i])
    assert g==rows[i]['geom'] and hashlib.sha256(x).hexdigest()==rows[i]['digest']
    return x
@torch.no_grad()
def grids(indices):
    batch=4
    # Threaded local decode, bounded outstanding work.
    with ThreadPoolExecutor(6) as pool:
        jobs={}
        for off in range(0,len(indices),batch):
            for j in range(off,min(off+3*batch,len(indices))):
                if j not in jobs:jobs[j]=pool.submit(get,indices[j])
            x=np.stack([jobs.pop(j).result() for j in range(off,min(off+batch,len(indices)))])
            g=enc(x,check=(off==0))[12].permute(0,2,3,1)
            yield off,g
            if off%160==0:print(name,'grid',off,len(indices),round(time.time()-start,1),round(torch.cuda.max_memory_allocated()/1e9,2))
X=torch.empty((len(tr),64,64,384),device='cuda')
for off,g in grids(tr):X[off:off+len(g)]=g
X=X.view(-1,384)
sd,mu=torch.std_mean(X,dim=0,unbiased=False)
sd=sd.clamp_min(1e-6)
X.sub_(mu).div_(sd)
weights=[]
for j in range(2):
    y=torch.as_tensor(Y[tr,j].ravel(),device='cuda')
    w=np.zeros(385)
    for c in C['C']:
        if continuation:w=np.load(W/f"space-{name}.npz")["weights"][:,len(weights)].astype(float)
        w=fit(X,y,c,w)
        weights.append(w)
del X
ww=torch.as_tensor(np.stack(weights).T,dtype=torch.float32,device='cuda')
pred=np.empty((len(dev),64,64,8),np.float32)
for off,g in grids(dev):pred[off:off+len(g)]=(((g-mu)/sd@ww[:-1])+ww[-1]).sigmoid().cpu().numpy()
assert np.isfinite(pred).all()
prefix='converged' if continuation else 'space'
np.savez(W/f'{prefix}-{name}.npz',weights=ww.cpu().numpy(),mu=mu.cpu().numpy(),sd=sd.cpu().numpy(),dev=dev,pred=pred)
save(E/f'{name}.json',dict(train=len(tr),val=len(dev),seconds=time.time()-start))
if name=='bloom':metrics(training=len(tr),validation=len(dev))
