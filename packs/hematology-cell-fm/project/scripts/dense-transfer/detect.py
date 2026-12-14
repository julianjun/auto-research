"""Train on each source separately, using only source development AP for selection."""
from dense_transfer.center import *
import sys
setup()
torch.backends.cudnn.allow_tf32=True
t0=time.monotonic()
runs=[];records=[]
for name in sys.argv[1:]:
    for mode in ['896','448','up']:
        print('loading',name,mode,flush=True)
        f=fields(name,mode)
        if mode!='up':y=targets(mode)
        for direction,t,v,q in [('A','pt','pv','bq'),('B','bt','bv','pq')]:
            it,iv,iq=map(fi,[t,v,q])
            file=ROOT/f'det-{direction}-{name}-{mode}.pt'
            if mode!='up':
                models={};aps={};cuts={}
                for lr in cfg['lr']:
                    for seed in seeds:
                        m=fitdet(f,y,it,seed,lr)
                        devpred=limit_boxes(predict(m,f,iv,mode))
                        val=fastap(devpred)
                        cut=workpoint(devpred)
                        models[lr,seed]=m;aps[lr,seed]=val['ap'];cuts[lr,seed]=cut
                        row=dict(name=name,direction=direction,mode=mode,lr=lr,seed=seed,**val,**operating(devpred,cut),loss=m.track)
                        runs.append(row);print(round(time.monotonic()-t0,2),'src',row,flush=True)
                best=max(cfg['lr'],key=lambda l:np.mean([aps[l,s] for s in seeds]))
                print('selected',direction,name,mode,best,flush=True)
                trainstates={s:dict(net={k:a.cpu() for k,a in models[best,s].state_dict().items()},threshold=cuts[best,s],lr=best,dev=aps[best,s]) for s in seeds}
                torch.save(trainstates,file)
                table(OUT/'development.csv',runs)
                for s in seeds:
                    if best!=cfg['lr'][0]:
                        model=models[cfg['lr'][0],s];cut=cuts[cfg['lr'][0],s]
                        p=limit_boxes(predict(model,f,iq,mode))
                        records.append(dict(name=name,direction=direction,train=mode,test=mode,seed=s,selected=0,lr=cfg['lr'][0],**(fastap(p) if direction=='A' else {}),**operating(p,cut)))
            for train in (['896','448'] if mode=='448' else ['896']):
                states=torch.load(ROOT/f'det-{direction}-{name}-{train}.pt',weights_only=False,map_location='cpu')
                for seed in seeds:
                    st=states[seed];m=center_head();m.load_state_dict(st['net']);m.eval()
                    full=predict(m,f,iq,mode);p=limit_boxes(full)
                    storeboxes(ROOT/f'pred-{direction}-{name}-{train}-{mode}-{seed}.npz',full)
                    val=fastap(p) if direction=='A' else {}
                    row=dict(name=name,direction=direction,train=train,test=mode,seed=seed,selected=1,lr=st['lr'],source_ap=st['dev'],**val,**operating(p,st['threshold']))
                    print('query',row,flush=True);records.append(row)
                    if train==mode and st['lr']==cfg['lr'][0]:records.append({**row,'selected':0})
                table(OUT/'predictions.csv',records)
        del f
        if mode!='up':del y
        torch.cuda.empty_cache()
def avg(n):return np.mean([r['ap'] for r in records if r['name']==n and r['direction']=='A' and r['selected'] and r['test']=='896'])
metrics(**{f'ap_{n}':avg(n) for n in sys.argv[1:]},seconds=time.monotonic()-t0,gpu_peak_mb=torch.cuda.max_memory_allocated()/1048576)
