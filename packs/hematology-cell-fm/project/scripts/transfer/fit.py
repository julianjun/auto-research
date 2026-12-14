"""Fit all prespecified source heads, select without observing targets and issue a lock."""
from transfer.heads import *
from concurrent.futures import ProcessPoolExecutor
import sklearn
P=manifest('pbc')
train=col(P,'split')=='train'
dev=~train
Y=labels(P)
assert not set(col(P,'group')[train])&set(col(P,'group')[dev])
assert train.sum()==8226
D=OUT/'heads'
D.mkdir(exist_ok=True)

def do(task):
    m,src,v=task; t=time.monotonic()
    x=project(feat(m,src),v)
    out={};records=[]
    def add(tag,y,mask,classes=None,weighted=True,cs=None):
        a=train&mask;b=dev&mask
        model,st=fit(x,y,a,b,cs,weighted)
        for k,val in model.items():out[tag+'_'+k]=val
        score=apply(model,x[b])
        out[tag+'_dev']=score
        info=dict(model=m,view=src,readout=v,task=tag,weight='balanced' if weighted else 'none',train=int(a.sum()),dev=int(b.sum()),**st)
        if classes is not None:info.update(classes=json.dumps(classes.tolist()))
        if score.shape[1]==1:
            info.update(dev_auc=roc_auc_score(y[b],score.ravel()),positive=int(y[b].sum()))
        records.append(info)
        return st['selected']
    if src=='pbc':
        c=add('five',Y,True)
        if v==main(m):
            add('unweighted',Y,True,weighted=False,cs=[c])
            add('sne',Y,(Y!=4)|(col(P,'sub')=='SNE'))
            for k in list(P[0])[7:]:
                cats,y=np.unique(col(P,k),return_inverse=True)
                add(k,y,True,classes=cats,cs=[1.],weighted=False)
    for k,(keep,y) in binary(P).items():add(k,y,keep)
    np.savez(D/f'{m}-{src}-{v}.npz',**out)
    print('FIT',m,src,v,'heads',len(records),'seconds',round(time.monotonic()-t,1))
    return records

if __name__=='__main__':
    logconfig()
    print('sklearn',sklearn.__version__,'class order',CL,'weights',train.sum()/(5*np.bincount(Y[train])))
    tasks=[(m,s,v) for s in ('pbc','ccrop') for m in C['models'] if m in VIT or s=='pbc' for v in variants(m,s=='ccrop')]
    for m,s in set((m,s) for m,s,_ in tasks):
        file=OUT/f'{m}-{s}.npy'
        assert sha(file)==json.loads(file.with_suffix('.json').read_text())['sha']
    with ProcessPoolExecutor(28) as pool:
        records=[r for group in pool.map(do,tasks) for r in group]
    table(OUT/'source-scores.csv',records)
    artifacts={str(p.relative_to(OUT)):sha(p) for p in list(D.glob('*.npz'))+[OUT/'source-scores.csv',OUT/'inputs.json',OUT/'pbc.csv']}
    assert len(artifacts)==len(tasks)+3
    save(OUT/'locked.json',dict(config=sha(CFG),encoder=sha('src/transfer/encoder.py'),heads=sha('src/transfer/heads.py'),
        fit=sha(__file__),artifacts=artifacts,source=sha(OUT/'pbc.csv'),order=CL))
    print('lock',sha(OUT/'locked.json'))
    metrics(fits=len(records),**{r['model']+'_dev_f1':r['dev_f1'] for r in records if r['task']=='five' and r['readout']==main(r['model'])})

