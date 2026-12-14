"""Patient support experiments for matched-scale source model, original 896 input."""
from dense_transfer.center import *
import sys
setup()
t0=time.monotonic()
rows=[];summary=[];query=fi('bq')
y=targets('896')
resid={}
def rate(pred,cut):
    stats=operating(pred,cut,True)
    return stats[0],np.array([r['hit'] for r in stats[2]],int)
for name in sys.argv[1:]:
    start=time.monotonic()
    while not (ROOT/f'pred-A-{name}-896-896-43.npz').exists():
        if time.monotonic()-start>2900:raise TimeoutError(name)
        time.sleep(10)
    print('loading',name,flush=True)
    states=torch.load(ROOT/f'det-A-{name}-896.pt',weights_only=False,map_location='cpu')
    f=fields(name,'896')
    def refit(seed,ids,part,steps):
        return fitdet(f,y,ids,seed,cfg['tune_lr'],states[seed]['net'],part,steps)
    perf=defaultdict(list);base={};models={};z={}
    for seed in seeds:
        val=fi('pv');rng=np.random.default_rng(seed)
        sel=rng.choice(val,5,replace=False).tolist();rest=[i for i in val if i not in sel]
        for steps in cfg['tune_steps']:
            pp=predict(refit(seed,sel,'all',steps),f,rest,'896')
            perf[steps].append(fastap(pp)['ap'])
        weights=states[seed]
        m=center_head();m.load_state_dict(weights['net']);models[seed]=m.eval()
        pp=limit_boxes(readboxes(ROOT/f'pred-A-{name}-896-896-{seed}.npz'))
        base[seed]=pp
        ap,bs=fastap(pp,True);op,hits=rate(pp,weights['threshold'])
        z[seed]=ap,bs,op,hits
    steps=max(perf,key=lambda k:np.mean(perf[k]))
    print(name,'sim',perf,'steps',steps,flush=True)
    for kind in ['positive','random']:
        for k in [5,1,10]:
            variants=defaultdict(list)
            for draw in C['support_seeds']:
                ss=supports(kind,draw,k);sup=[s['idx'] for s in ss]
                boxes=sum(r['boxes'] for r in ss)
                for seed in seeds:
                    ap0,bs0,op0,h0=z[seed]
                    for part in ['cal','last','all','source']:
                        cut=states[seed]['threshold'];ap=ap0;bs=bs0;op=op0;hits=h0
                        if boxes and part=='cal':
                            psp=limit_boxes(predict(models[seed],f,sup,'896'))
                            cut=workpoint(psp)
                            op,hits=rate(base[seed],cut)
                        elif boxes:
                            ids=sup if part!='source' else np.random.default_rng(draw).choice(fi('pt'),k,replace=False).tolist()
                            mm=refit(seed,ids,'all' if part=='source' else part,steps)
                            pp=limit_boxes(predict(mm,f,query,'896'))
                            if k==5 and kind=='positive' and part=='all':
                                ap,bs=fastap(pp,True)
                                storeboxes(OUT/f'{name}-{seed}-{draw}.npz',pp)
                            else:ap=fastap(pp)
                            op,hits=rate(pp,cut)
                        row=dict(name=name,kind=kind,k=k,draw=draw,seed=seed,part=part,steps=steps,boxes=boxes,**ap,**op,ap0=ap0['ap'],recall0=op0['recall'],per_blank0=op0['per_blank'],regained=int((hits>h0).sum()),lost=int((hits<h0).sum()))
                        rows.append(row);variants[part].append((row,bs-bs0))
            for part,results in variants.items():
                means={key:np.mean([r[key] for r,b in results]) for key in ['ap','ap50','ap75','recall','hits','per_blank','regained','lost','ap0','recall0','per_blank0','boxes']}
                row=dict(name=name,kind=kind,k=k,part=part,**means,delta=means['ap']-means['ap0'])
                if k==5 and part=='all' and kind=='positive':
                    ds=np.mean([b for r,b in results],0)
                    row.update(interval(row['delta'],ds));resid[name]=ds
                if part=='all':print(round(time.monotonic()-t0),row,flush=True)
                summary.append(row)
            table(OUT/'runs.csv',rows);table(OUT/'summary.csv',summary)
    del f;torch.cuda.empty_cache()
primary=[r for r in summary if 'p' in r]
holm([r for r in primary if r['name']!='dino'])
table(OUT/'summary.csv',summary)
panel('五份完整阳性标注能救回多少定位','AP',['零标注','一份改头','五份校准','五份末层','五份改头','五份仅源','十份改头'],[[r['name'],round(100*r['ap0'],2),*[round(100*next(t['ap'] for t in summary if t['name']==r['name'] and t['kind']=='positive' and t['part']==part and t['k']==k),2) for k,part in [(1,'all'),(5,'cal'),(5,'last'),(5,'all'),(5,'source'),(10,'all')]]] for r in primary],'每人一张完整阳性图，五份实际 5–19 框。阈值只改变操作点，不改变 AP。98 人配对区间，三种子五套支持重复不增加人数。')
metrics(**{r['name']:r['delta'] for r in primary})
