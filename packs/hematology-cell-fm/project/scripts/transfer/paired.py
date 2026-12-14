"""Paired method contrasts of already scored class transitions. Descriptive, post hoc."""
from transfer.results import *

def one(ds):
    group=col(manifest(ds),'group')
    labels_=labels(manifest(ds))
    select=labels_==2
    g=group_index(group[select]);actual=select.sum()
    counts=np.bincount(g)
    methods=C['models'];headnames=['weighted','unweighted']
    flags=[];cases=[];keys=[]
    for m in methods:
        d=get(ds,m);near=d['nn'][select]
        for tag,v in zip(headnames,[main(m),'unweighted']):
            base=d[v].argmax(1)[select]
            for k,c in enumerate(CL):
                x=(near==k).astype(int)-(base==k)
                keys.append((m,tag,c))
                flags.append(sums(g,x))
                cases.append(dict(dataset=ds,model=m,base=tag,outcome=c,n=actual,lr_count=(base==k).sum(),
                                  nn_count=(near==k).sum(),delta=x.mean(),groups=len(counts)))
    x=np.stack(flags,1)
    samples=np.concatenate([(w@x)/(w@counts)[:,None] for w in weights(len(counts))])
    contrasts=[]
    for i,(m,tag,c) in enumerate(keys):
        r=cases[i];r.update(**notation(samples[:,i]))
        for q in methods[methods.index(m)+1:]:
            j=keys.index((q,tag,c));v=x[:,i]-x[:,j]
            loo=(v.sum()-v)/(actual-counts)
            contrasts.append(dict(dataset=ds,model=m,against=q,base=tag,outcome=c,delta=r['delta']-cases[j]['delta'],
                              **notation(samples[:,i]-samples[:,j]),min_loo=loo.min(),max_loo=loo.max()))
    return cases,contrasts

if __name__=='__main__':
    logconfig()
    with ProcessPoolExecutor(4) as pool:parts=list(pool.map(one,C['external']))
    rows=[x for a,b in parts for x in a];comparisons=[x for a,b in parts for x in b]
    old={(r['dataset'],r['model'],r['predicted']):float(r['delta']) for r in read(OUT/'transition-deltas.csv') if r['truth']=='LY' and r['alt']=='nn'}
    for r in rows:
        if r['base']=='weighted':assert r['delta']==old[r['dataset'],r['model'],r['outcome']]
    table(OUT/'ly-rates.csv',rows);table(OUT/'ly-paired.csv',comparisons)
    metrics(**{x['dataset']+'_neu_contrast':x['delta'] for x in comparisons if x['model']=='bloom' and x['against']=='red' and x['base']=='weighted' and x['outcome']=='NEU'})

