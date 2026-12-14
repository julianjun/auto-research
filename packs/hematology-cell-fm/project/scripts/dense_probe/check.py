from dense_probe.backbone import *
use_fp32()
torch.manual_seed(17)
save_meta()
rows=[]
for name in C['models']:
    try:
        b=Frozen(name)
        for g in [32,36]:
            n=g*b.patch
            x=torch.randint(256,(16,n,n,3),dtype=torch.uint8,device='cuda')
            layers=(6,9,10,11,12)
            b.forward(x,layers,[dims(300,350,n)]*len(x),check=True)
            torch.cuda.synchronize()
            start=time.monotonic()
            for i in range(5):b.forward(x,layers)
            torch.cuda.synchronize()
            ips=80/(time.monotonic()-start)
            log(name,g,'synthetic images/s',round(ips,1))
            rows.append(dict(model=name,patches=g*g,parameters=b.params,prefix=b.prefix,ips=ips))
        del b
        import gc
        gc.collect()
    except Exception:
        import traceback
        traceback.print_exc()
table(OUT/'synthetic.csv',rows)
write(OUT/'metrics.json',dict(overall=dict(validated=len(rows)//2)))
assert len(rows)==16
