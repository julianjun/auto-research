import os,subprocess,sys,time
from transfer.common import *

def launch(mode,devices):
    jobs=[]
    for device,spec in enumerate(devices):
        if spec:
            env=dict(os.environ,CUDA_VISIBLE_DEVICES=str(device))
            jobs.append(subprocess.Popen([sys.executable,__file__,mode,str(device),spec],env=env))
    status=[j.wait() for j in jobs]
    if any(status):raise RuntimeError(str(status))

def job(mode,gpu,spec):
    import torch
    from transfer.encoder import Encoder
    torch.set_num_threads(1)
    torch.manual_seed(42)
    torch.backends.cuda.matmul.allow_tf32=False
    torch.backends.cudnn.allow_tf32=False
    batch=32 if gpu<2 else 96
    print('GPU',gpu,'batch',batch,'torch',torch.__version__,'precision float32')
    for part in spec.split(';'):
        name,*domains=part.split(',')
        start=time.monotonic()
        enc=Encoder(name)
        torch.cuda.reset_peak_memory_stats()
        init=time.monotonic()-start
        with torch.inference_mode():
            if mode=='timing':
                x=np.load(OUT/'pbc.npy',mmap_mode='c')
                assert x.shape==(10283,224,224,3)
                indices=np.random.default_rng(42).permutation(len(x))[:384]
                a=x[indices].copy()
                f=enc.forward(a[:batch],check=True)
                assert torch.isfinite(f).all()
                if name in VIT: assert list(f.shape[1:])==[4,2,384]
                else: assert f.shape[1]==dict(conv=768,eff=1280)[name]
                torch.cuda.synchronize()
                t=time.monotonic()
                arr=torch.cat([enc.forward(a[j:j+batch]) for j in range(0,len(a),batch)]).cpu().numpy()
                assert np.isfinite(arr).all()
                np.testing.assert_allclose(arr[:batch],f.cpu().numpy(),rtol=1e-5,atol=1e-5)
                rate=len(a)/(time.monotonic()-t)
                record=dict(model=name,digest=enc.digest,params=enc.params,init_s=round(init,3),gpu=gpu,batch=batch,n=len(a),
                    per_s=round(rate,2),peak_mib=round(torch.cuda.max_memory_allocated()/2**20,1),
                    shape=list(f.shape[1:]),expected_min=round((76021+(10283 if name in VIT else 0))/rate/60,2),
                    max_cls_error=getattr(enc,'checkerr',None))
                print('TIMING',record)
                save(OUT/('timing-'+name+'.json'),record)
            else:
                for ds in domains:
                    t=time.monotonic()
                    x=np.load(OUT/(ds+'.npy'),mmap_mode='c')
                    mask=np.load(OUT/'regions.npy',mmap_mode='c') if ds=='ccrop' else None
                    assert not(mask is not None and name not in VIT)
                    buf=[]
                    for j in range(0,len(x),batch):
                        f=enc.forward(x[j:j+batch],None if mask is None else mask[j:j+batch],check=(j==0))
                        buf.append(f.cpu().numpy())
                    arr=np.concatenate(buf)
                    assert np.isfinite(arr).all() and len(arr)==len(x)
                    file=OUT/f'{name}-{ds}.npy'
                    np.save(file,arr)
                    stat=dict(model=name,domain=ds,shape=list(arr.shape),seconds=round(time.monotonic()-t,3),gpu=gpu,
                        batch=batch,peak_mib=round(torch.cuda.max_memory_allocated()/2**20,1),sha=sha(file),
                        manifest=sha(OUT/(dict(ccrop='pbc',focus='mf').get(ds,ds)+'.csv')),weight=enc.digest)
                    print('ENCODE',stat)
                    save(file.with_suffix('.json'),stat)
                    del arr,buf,f
        del enc
        import gc
        gc.collect(); torch.cuda.empty_cache()

if __name__=='__main__':
    mode=sys.argv[1]
    if len(sys.argv)>2:job(mode,int(sys.argv[2]),sys.argv[3])
    else:
        logconfig()
        if mode=='timing':
            launch(mode,['eff','conv','bloom;red','dino'])
            stats=[json.loads((OUT/f'timing-{m}.json').read_text()) for m in C['models']]
            table(OUT/'timing.csv',stats)
            metrics(**{r['model']+'_per_s':r['per_s'] for r in stats})
        elif mode in ('source','external'):
            d=json.loads((OUT/'inputs.json').read_text())
            ds=['pbc','ccrop','regions'] if mode=='source' else C['external']+['focus']
            for name in ds:
                assert sha(OUT/(name+'.npy'))==d[name+'.npy']
            for name in (['pbc'] if mode=='source' else C['external']):
                assert sha(OUT/(name+'.csv'))==d[name+'.csv']
            if mode=='external':
                lock=json.loads((OUT/'locked.json').read_text())
                assert lock['config']==sha(CFG) and lock['encoder']==sha('src/transfer/encoder.py')
                for p,digest in lock['artifacts'].items():assert sha(OUT/p)==digest
            if mode=='source':
                specs=['eff,pbc','conv,pbc','bloom,pbc,ccrop;red,pbc,ccrop','dino,pbc,ccrop']
            else:
                specs=['eff,ku,wbc,cy,mf,focus','conv,ku,wbc,cy,mf,focus',
                       'bloom,ku,wbc,cy,mf,focus;red,ku,wbc','dino,ku,wbc,cy,mf,focus;red,cy,mf,focus']
            launch(mode,specs)
            records=[json.loads((OUT/f'{m}-{s}.json').read_text()) for m in C['models'] for s in ds
                if s!='regions' and (s!='ccrop' or m in VIT)]
            table(OUT/f'encode-{mode}.csv',records)
            metrics(views=sum(r['shape'][0] for r in records),forward_io_s=sum(r['seconds'] for r in records))
        else:raise ValueError(mode)
