from bloom_audit.spatial import *
from dense_transfer.features import FeatureGrid
import torch
from concurrent.futures import ThreadPoolExecutor
note()
name=sys.argv[1];sel=load('space-choices.json')[name]
rows=[r for r in load('bm.json') if r['split']=='test']
z=archive();enc=FeatureGrid(name)
f=np.load(W/f'converged-{name}.npz')
mu,sd=(torch.as_tensor(f[k],device='cuda') for k in ('mu','sd'))
weights=torch.as_tensor(f['weights'][:,[sel[k]['idx'] for k in ('center','mask')]],device='cuda')
start=time.time();report=[]
def get(r):
    x,g=rawbm(z,r)
    assert g==r['geom'] and hashlib.sha256(x).hexdigest()==r['digest']
    return x
@torch.no_grad()
def run():
    pred=np.empty((len(rows),7,64,64,2),np.float32)
    with ThreadPoolExecutor(6) as pool:
        for i in range(0,len(rows),4):
            g=rows[i:i+4]
            raw=list(pool.map(get,g))
            for l,d in enumerate(C['shift']):
                x=np.stack([move(t,d) for t in raw])
                z=enc(x,check=(i==0 and l==0))[12].permute(0,2,3,1)
                norm=enc.outputs[12][:,1:].norm(dim=-1).view(len(g),64,64)
                out=((z-mu)/sd@weights[:-1]+weights[-1]).sigmoid()
                pred[i:i+len(g),l]=out.cpu().numpy()
                if l==0:clean=z
                for j,r in enumerate(g):
                    a,b,w,h=r['geom']
                    for idx,u,v,tol in objects(r):
                        x0=(a+u*w/r['w'])/14-.5
                        y0=(b+v*h/r['h'])/14-.5
                        def interp(V,x):
                            k=int(np.floor(x));t=x-k;q=int(np.clip(np.floor(y0),0,62));s=np.clip(y0-q,0,1)
                            return ((1-s)*((1-t)*V[j,q,k%64]+t*V[j,q,min(k+1,63)])+s*((1-t)*V[j,q+1,k%64]+t*V[j,q+1,min(k+1,63)]))
                        xd=float(np.clip(x0+d/14,0,63))
                        cs=torch.cosine_similarity(interp(z,xd),interp(clean,x0),dim=0)
                        report.append(dict(id=r['id'],target=idx,shift=d,cos=float(cs),prenorm=float(interp(norm,xd))))
            if i%60==0:print(name,'test fields',i,round(time.time()-start,1))
    np.save(W/f'shift-{name}.npy',pred)
    table(W/f'shift-{name}.csv',report)
    table(E/f'{name}.csv',report)
    if name=='bloom':metrics(fields=len(rows),offsets=len(C['shift']))
run()
