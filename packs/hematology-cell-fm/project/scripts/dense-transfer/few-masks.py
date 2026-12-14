"""Matched target budgets. Only the selected support cell in each field is available."""
from dense_transfer.masks import *
setup()
y=loadseg()
rows=[];stats=[];final=[];costs=[]
query=ci('bq');w=macro(query)
for kind in ['positive','random']:
    for ds in C['support_seeds']:
        for k in C['shots']:
            selected=supports(kind,ds,k)
            costs.append(dict(kind=kind,draw=ds,k=k,boxes=sum(r['boxes'] for r in selected),masks=sum(r['cell'] is not None for r in selected)))
table(OUT/'costs.csv',costs)
for name in names:
    x=tokens(name,12)
    base=read(ROOT/f'gold-A-{name}.json')
    assert base['ids']==query
    weights=torch.load(ROOT/f'seg-A-{name}.pt',map_location='cpu',weights_only=True)
    def refit(seed,ids,part,steps):
        return fitseg(x,y,ids,seed,cfg['tune_lr'],weights[seed],part,steps)
    # Simulate support from source development. Hold out all siblings from the same field.
    perf=defaultdict(list)
    for seed in seeds:
        val=ci('pv');rng=np.random.default_rng(seed)
        fields=rng.choice(sorted({cells[c][0]['idx'] for c in val}),5,replace=False)
        supp=[int(rng.choice([c for c in val if cells[c][0]['idx']==f])) for f in fields]
        ev=[c for c in val if cells[c][0]['idx'] not in fields]
        for steps in cfg['tune_steps']:
            perf[steps].append(dev(logits(refit(seed,supp,'all',steps),x,ev),y,ev)[0])
    steps=max(perf,key=lambda t:np.mean(perf[t]))
    print(name,'source adaptation',perf,'steps',steps,flush=True)
    gold=np.array(base['dice'])
    config={}
    for kind in ['positive','random']:
        for k in [5,1,10]:
            variants=defaultdict(list)
            for draw in C['support_seeds']:
                ss=supports(kind,draw,k)
                sup=[s['cell'] for s in ss if s['cell'] is not None]
                for j,seed in enumerate(seeds):
                    m=net();m.load_state_dict(weights[seed]);m.eval()
                    for part in ['cal','last','all','source']:
                        cut=0
                        if not sup:
                            val=gold[j]
                        else:
                            mm=m
                            if part=='cal':cut=dev(logits(m,x,sup),y,sup,cfg['calibration'])[1]
                            elif part=='source':
                                ids=np.random.default_rng(draw).choice(ci('pt'),len(sup),replace=False).tolist()
                                mm=refit(seed,ids,'all',steps)
                            else:mm=refit(seed,sup,part,steps)
                            val=scores(query,hard(logits(mm,x,query),cut),False)
                        variants[part].append([val,gold[j]])
                        rows.append(dict(kind=kind,name=name,k=k,draw=draw,seed=seed,part=part,steps=steps,labels=len(sup),cut=cut,dice=(w@val).mean(),delta=(w@(val-gold[j])).mean()))
            for part,results in variants.items():
                a,b=np.moveaxis(np.array(results),1,0)
                val=w@a.mean(0);delta=val-w@b.mean(0)
                z=dict(kind=kind,name=name,k=k,part=part,dice=val.mean(),baseline=(w@b.mean(0)).mean(),recovered=((a>=.5)&(b<.5)).sum(1).mean(),lost=((a<.5)&(b>=.5)).sum(1).mean(),**paired(delta))
                stats.append(z)
                if kind=='positive':
                    config[part,k]=z
                    if part=='all':print(z,flush=True)
                if k==5:np.savez(OUT/f'{name}-{kind}-{part}.npz',ids=query,score=a,base=b)
            table(OUT/'runs.csv',rows)
    final.append([name,*[round(100*v,2) for v in [config['all',5]['baseline'],config['all',1]['dice'],config['cal',5]['dice'],config['last',5]['dice'],config['all',5]['dice'],config['source',5]['dice'],config['all',10]['dice']]]])
for part in ['cal','last','all','source']:
    holm([r for r in stats if r['k']==5 and r['part']==part and r['kind']=='positive' and r['name']!='dino'])
table(OUT/'summary.csv',stats)
panel('只补五个轮廓，真值框内能否勾得更准','Dice',['不适配','一例改头','五例调阈值','五例末层','五例改头','五例仅源','十例改头'],final,'三次源训练乘五套患者。源端模拟选步数，BN 运行统计冻结；线性头全调只比末层多 BN 仿射参数。')
metrics(**{r['name']:r['mean'] for r in stats if r['k']==5 and r['part']=='all' and r['kind']=='positive'})
