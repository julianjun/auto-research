"""Dense probes with paired seeds and source-only hyperparameter selection."""
from dense_transfer.masks import *
setup()
y=loadseg()
report=[];breakdown=[];units={};runs=[];deltas=[]
start=time.time()
for layer in [12,6,9]:
    for name in names:
        x=tokens(name,layer)
        for direction,t,v,q in [('A','pt','pv','bq'),('B','bt','bv','ptpv')]:
            train,valid,query=map(ci,[t,v,q])
            w=macro(query)
            models={};perfs={}
            for lr in cfg['lr']:
                for seed in seeds:
                    m=fitseg(x,y,train,seed,lr)
                    models[lr,seed]=m
                    perfs[lr,seed]=dev(logits(m,x,valid),y,valid)[0]
            best=max(cfg['lr'],key=lambda lr:np.mean([perfs[lr,s] for s in seeds]))
            print(direction,layer,name,'chosen',best,'source',perfs,flush=True)
            fixed=[];vals=[];ell=read(ROOT/f'ellipse-{q}.json')
            assert query==ell['ids']
            heads={}
            for seed in seeds:
                for lr in dict.fromkeys([best,cfg['lr'][0]]):
                    m=models[lr,seed]
                    z=logits(m,x,query)
                    pred=hard(z)
                    if lr==best:
                        val=scores(query,pred)
                        vals.append(val)
                        if layer==12:
                            heads[seed]={k:a.cpu() for k,a in m.state_dict().items()}
                        if seed==seeds[0]:
                            np.save(OUT/f'{direction}-{name}-{layer}.npy',z.half().cpu().numpy())
                        d=val[:,0]
                    else:d=scores(query,pred,False)
                    if lr==cfg['lr'][0]:fixed.append((w@d).mean())
                    runs.append(dict(direction=direction,layer=layer,name=name,seed=seed,lr=lr,selected=lr==best,source224=perfs[lr,seed],dice=(w@d).mean()))
            if layer==12:torch.save(heads,ROOT/f'seg-{direction}-{name}.pt')
            mean=np.mean(vals,0);g=w@mean;units[direction,name,layer]=g
            np.savez(OUT/f'{direction}-{name}-{layer}-scores.npz',ids=query,scores=np.stack(vals))
            if layer==12:save(ROOT/f'gold-{direction}-{name}.json',dict(ids=query,dice=np.stack(vals)[:,:,0]))
            row=dict(direction=direction,layer=layer,name=name,lr=best,groups=len(w),cells=len(query),source224=np.mean([perfs[best,s] for s in seeds]),fixed_dice=np.mean(fixed),**dict(zip(cols,g.mean(0))),**paired(g[:,0]),vs_ellipse=(g[:,0]-w@np.array(ell['scores'])[:,0]).mean())
            print(round(time.time()-start,1),row,flush=True);report.append(row)
            breakdown+=report_slices(mean,query,direction=direction,name=name,layer=layer)
            table(OUT/'summary.csv',report);table(OUT/'runs.csv',runs);table(OUT/'slices.csv',breakdown)
for direction in ['A','B']:
    for layer in [12,6,9]:
        for i in [0,3]:
            contrasts=[dict(direction=direction,layer=layer,metric=cols[i],name=n,baseline='dino',**paired(units[direction,n,layer][:,i],units[direction,'dino',layer][:,i])) for n in names[:2]]
            holm(contrasts);deltas+=contrasts
        if layer!=12:
            for n in names:
                deltas.append(dict(direction=direction,name=n,layer=layer,metric='dice',baseline='same-L12',**paired(units[direction,n,layer][:,0],units[direction,n,12][:,0])))
table(OUT/'deltas.csv',deltas)
panel('同一个细胞给准框，哪一层更容易勾边','Dice',['到 BM 末层','到 BM 第六层','到 BM 第九层','到 PCMMD 末层','到 PCMMD 第六层','到 PCMMD 第九层'],[[n,*[round(100*units[d,n,l][:,0].mean(),2) for d in ['A','B'] for l in [12,6,9]]] for n in names],'两方向分别从源开发集选设置。BM 按患者，PCMMD 按母视野，均为三个种子均值，不能当成整图自动分割。')
metrics(**{'bm_'+n:units['A',n,12][:,0].mean() for n in names},gpu_peak_mb=torch.cuda.max_memory_allocated()/1048576,seconds=time.time()-start)
