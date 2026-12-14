from transfer.stats import *
from transfer.heads import *
from itertools import combinations
from concurrent.futures import ProcessPoolExecutor
from threadpoolctl import threadpool_limits

def get(ds,m):
    p=OUT/'predictions'/f'{m}-{ds}.npz'
    assert sha(p)==json.loads((OUT/'prediction-index.json').read_text())[p.name]
    with np.load(p) as obj:
        return dict(obj)

def pairs():
    return list(combinations(C['models'],2))

def compare5(ds):
    rows=manifest(ds)
    y=labels(rows);group=col(rows,'group');sub=col(rows,'sub')
    preds={};logits={}
    for m in C['models']:
        data=get(ds,m)
        for v in variants(m)+['unweighted','nn']:
            preds[m,v]=data[v].argmax(1) if v!='nn' else data[v]
        logits[m]=data[main(m)]
    matrix=np.stack(list(preds.values()),1)
    with threadpool_limits(limits=10 if ds=='cy' else 2,user_api='blas'):
        boots=boot_f1(y,group,matrix)
    total=[];deltas=[];switch=[];types=[]
    f={};b={}
    for i,((m,v),pr) in enumerate(preds.items()):
        info=report(y,pr)
        f[m,v]=info['f1'];b[m,v]=boots[:,i]
        total.append(dict(dataset=ds,model=m,readout=v,primary=int(v==main(m)),n=len(y),groups=len(set(group)),
                          **info,**notation(boots[:,i])))
        if v in [main(m),'nn','unweighted']:
            for k in np.unique(sub):
                mask=sub==k
                types.append(dict(dataset=ds,model=m,readout=v,subtype=k,n=mask.sum(),groups=len(set(group[mask])),
                                  recall=(y[mask]==pr[mask]).mean(),predict_counts=json.dumps(np.bincount(pr[mask],minlength=5).tolist())))
        if v!=main(m):
            old=preds[m,main(m)]==y;new=pr==y
            for c in ['all']+CL:
                mask=np.ones(len(y),bool) if c=='all' else y==CL.index(c)
                switch.append(dict(dataset=ds,model=m,alternative=v,cell=c,n=mask.sum(),fixed=int((~old&new&mask).sum()),
                    broken=int((old&~new&mask).sum()),both_wrong=int((~old&~new&mask).sum()),both_correct=int((old&new&mask).sum())))
    def contrast(m,v,q,u):
        if (m,v)==(q,u):return
        deltas.append(dict(dataset=ds,model=m,readout=v,against=q,against_readout=u,
                            delta=f[m,v]-f[q,u],**notation(b[m,v]-b[q,u])))
    for m,q in pairs():
        contrast(m,main(m),q,main(q))
        for v in ('nn','unweighted'):contrast(m,v,q,v)
        if m in VIT and q in VIT:
            for v in variants(m):
                if v!=main(m):contrast(m,v,q,v)
    for m,v in preds:contrast(m,v,m,main(m))
    # Classification mapping sensitivity on KU, excluding true band cells for both branches.
    if ds=='ku':
        mask=sub!='BNE';assert mask.sum()==4866
        sens=[]
        for m in C['models']:
            a=preds[m,main(m)][mask];p=get('ku',m)['sne'].argmax(1)[mask]
            z=boot_f1(y[mask],group[mask],np.stack([a,p],1))
            f0=report(y[mask],a)['f1'];f1=report(y[mask],p)['f1']
            sens.append(dict(model=m,retained=len(a),all_f1=f[m,main(m)],remove_band_test=f0,sne_source=f1,delta=f1-f0,**notation(z[:,1]-z[:,0])))
        table(OUT/'mapping.csv',sens)
    print(ds,'primary macro F1',[(m,round(f[m,main(m)],5)) for m in C['models']])
    return total,deltas,switch,types

