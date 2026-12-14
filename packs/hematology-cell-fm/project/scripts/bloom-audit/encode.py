"""Cache only frozen summaries. Source perturbations use the held-out patient's own training fold."""
from bloom_audit.base import *
from concurrent.futures import ThreadPoolExecutor
import torch
name,stage=sys.argv[1:]
note()
m=load(stage+'.json');rows=m['rows'];pat=m['pat']
source=stage=='source';patients=pat[:82] if source else pat[82:]
ids=sorted(set(i for r in patients if r['cohort']!='hehr' for i in r['raw'])|set(np.array(m['bags'])[slice(None,82) if source else slice(82,None)].ravel()))
axes={p['p']:m['axes'][str(p['fold'])]['delta'] for p in patients}
z=arch()
def decode(i):
    r=rows[i]
    buf=(H/r['name']).read_bytes() if r['name'].endswith('.tif') else z.read(r['name'])
    a=Image.open(io.BytesIO(buf)).convert('RGB')
    assert hashlib.sha256(np.asarray(a)).hexdigest()==r['rgb']
    x=resize(a)
    return x,cv2.resize(cv2.resize(x,(8,8),interpolation=cv2.INTER_AREA),(224,224),interpolation=cv2.INTER_LINEAR)
@torch.inference_mode()
def encode():
    enc=build_model(name)
    rgb=torch.as_tensor(lin,device='cuda')
    wt=torch.as_tensor(lum,device='cuda')
    variants=['clean','mid','blur','p','m','pp','mm']
    out=np.empty((len(variants),len(ids),2,384),np.float32)
    clips=[];t=time.time()
    with ThreadPoolExecutor(10) as pool:
        def schedule(off):
            return [pool.submit(decode,i) for i in ids[off:off+128]]
        pending=schedule(0)
        for start in range(0,len(ids),128):
            batch=ids[start:start+128]
            now,pending=pending,schedule(start+128)
            x,b=[np.stack(v) for v in zip(*(a.result() for a in now))]
            x=torch.as_tensor(x,device='cuda')
            a=enc.forward(x,check=(start==0))
            features=[a[:,3],a[:,1],enc.forward(b)[:,3]]
            xlin=rgb[x.long()]
            lv=xlin@wt
            direction=torch.as_tensor([[a,0,b] for a,b in (axes[rows[i]['p']] for i in batch)],dtype=torch.float32,device='cuda')[:,None,None,:]
            clip=[]
            for d in (.25,-.25,.5,-.5):
                shifted=xlin*torch.exp(direction*d)
                shifted*= (lv/(shifted@wt).clamp_min(1e-9)).unsqueeze(-1)
                clip.append((shifted.max(-1).values>1).float().mean((1,2)))
                v=shifted.clamp(0,1)
                x2=(255*torch.where(v<=.0031308,12.92*v,1.055*v**(1/2.4)-.055)).float()
                if start==0:print(name,'dose',d,'max pixel change',float((x2-x.float()).abs().max()),'mean',float((x2-x.float()).abs().mean()))
                features.append(enc.forward(x2)[:,3])
            clips.append(torch.stack(clip,1).cpu().numpy())
            out[:,start:start+len(batch)]=torch.stack(features).cpu().numpy()
            if start%2560==0:print(stage,name,start,len(ids),round(time.time()-t,1))
    assert np.isfinite(out).all()
    clip=np.vstack(clips)
    np.savez(W/f'{stage}-{name}.npz',idx=ids,clip=clip,manifest=sha(W/(stage+'.json')),**dict(zip(variants,out)))
    print('done',stage,name,len(ids),clip.mean(0),time.time()-t)
    save(E/f'{name}.json',dict(n=len(ids),clips=clip.mean(0),seconds=time.time()-t))
    if name=='bloom':metrics(images=len(ids),variants=len(variants)-1)
encode()
