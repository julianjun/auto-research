from bloom_audit.base import *
import torch
note()
print('torch',torch.__version__)
train={r['Patient_ID'] for r in read(A/'Images_metadata_table.csv') if r['Cohort']=='Discovery'}
with arch() as z:
    names=[n for n in z.namelist() if n.split('/')[0] in train and '/Signed slides/' in n and n.lower().endswith('.jpg')]
    images=[Image.open(io.BytesIO(z.read(n))).convert('RGB') for n in np.random.default_rng(seed).choice(names,384,replace=False)]
    x=np.stack([resize(p) for p in images])
print('RGB',x.shape,Counter(p.size for p in images),'axis eligible',sum(color(np.asarray(p)) is not None for p in images))
out={}
with torch.inference_mode():
    for name in C['models']:
        enc=build_model(name)
        y=enc.forward(x[:32],check=True)
        assert torch.isfinite(y).all() and y.shape==(32,4,2,384)
        torch.cuda.synchronize()
        t=time.time()
        for b in np.split(x,3):
            y=enc.forward(b)
        torch.cuda.synchronize()
        out[name]=round(len(x)/(time.time()-t),1)
        print(name,'fps',out[name],'err',enc.checkerr,torch.cuda.max_memory_allocated())
        del enc
metrics(**out)
