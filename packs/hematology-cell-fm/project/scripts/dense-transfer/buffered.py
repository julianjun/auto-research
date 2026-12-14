"""Frozen feature extraction, no estimators or test-time statistics."""
from dense_transfer.features import *
from PIL import Image
import sys
trace()
records=read(ROOT/'manifest.json')
n=sum('cell' in g for r in records for g in r['gt'])
audit=[]
for name in sys.argv[1].split(','):
    model=FeatureGrid(name)
    for mode in sys.argv[2:]:
        cells=mode=='cell'
        sr=224 if cells else 448 if mode in ('448','up') else 896
        grid=64 if mode=='up' else sr//14
        ids=np.arange(n if cells else len(records))
        if mode=='up':ids=np.array([r['idx'] for r in records if r['split'] in ['bq','pq']])
        x=np.load(ROOT/('cells.npy' if cells else 'f%d.npy'%sr))
        batch={16:96,32:32,64:6}[grid]
        start=time.monotonic()
        layers=C['layers'] if cells else [12]
        target={l:ROOT/f'{name}-{mode}-{l}.npy' for l in layers}
        sinks={l:open(str(p)+'.part','wb',buffering=8*1024**2) for l,p in target.items()}
        for f in sinks.values():np.lib.format.write_array_header_1_0(f,dict(descr='<f2',shape=(len(ids),384,grid,grid),fortran_order=False))
        torch.cuda.reset_peak_memory_stats()
        for i in range(0,len(ids),batch):
            b=x[ids[i:i+batch],:,:,:3]
            if mode=='up':
                b=np.stack([np.asarray(Image.fromarray(v).resize((896,896),Image.Resampling.BICUBIC)) for v in b])
            with torch.autocast('cuda',dtype=torch.float16):
                feats=model(b,layers)
            for l,t in feats.items():
                a=t.half().cpu().numpy()
                assert np.bitwise_and(a.view('uint16'),0x7c00).max()<0x7c00
                sinks[l].write(memoryview(a).cast("B"))
            if i//batch%50==0:print(name,mode,i,len(ids),round(time.monotonic()-start,2),flush=True)
        for l,p in target.items():
            sinks[l].close();Path(str(p)+'.part').replace(p)
        save(ROOT/f'{name}-{mode}-ids.json',ids)
        row=dict(backbone=name,input=mode,images=len(ids),layers=len(layers),elapsed=time.monotonic()-start,peak_mb=torch.cuda.max_memory_allocated()/1048576)
        audit.append(row);print(row,flush=True)
        table(OUT/'throughput.csv',audit)
    del model
metrics(seconds=sum(r['elapsed'] for r in audit),max_mb=max(r['peak_mb'] for r in audit))
