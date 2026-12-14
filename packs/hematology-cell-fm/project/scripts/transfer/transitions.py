"""All true-class LR -> 1-NN transition matrices and group-paired rate differences."""
from transfer.results import *

def one(args):
    ds,c=args
    rows=manifest(ds);keep=labels(rows)==c
    g=group_index(col(rows,'group')[keep])
    count=sums(g,np.ones(len(g)))
    transitions=[];keys=[];totals=[];flags=[]
    for m in C['models']:
        d=get(ds,m)
        a=d[main(m)][keep].argmax(1)
        for alt in (['nn','unweighted','12.mean','12.concat'] if m in VIT else ['nn','unweighted']):
            b=d[alt][keep] if alt=='nn' else d[alt][keep].argmax(1)
            matrix=confusion_matrix(a,b,labels=np.arange(5))
            assert matrix.sum()==len(a)
            transitions.append(dict(dataset=ds,truth=CL[c],model=m,alt=alt,n=len(a),groups=len(count),lr_to_alt=json.dumps(matrix.tolist())))
            for k in range(5):
                inc=((a!=k)&(b==k));dec=((a==k)&(b!=k))
                signed=inc.astype(int)-dec
                keys.append(dict(dataset=ds,truth=CL[c],predicted=CL[k],model=m,alt=alt,n=len(a),groups=len(count),
                                 lr=int((a==k).sum()),alternative=int((b==k).sum()),leaving=int(dec.sum()),entering=int(inc.sum()),
                                 persistent=int((a==k).sum()-dec.sum()),delta=signed.mean()))
                totals.append(sums(g,signed))
                flags.append(sums(g,inc.astype(int)+dec))
    x=np.stack(totals,1)
    # Group rows with identical truth count and paired indicator vectors are exchangeable.
    gr,cnt=np.unique(np.column_stack((count,x)),return_counts=True,axis=0)
    rng=np.random.default_rng(C['seed'])
    chunks=[]
    with threadpool_limits(limits=1,user_api='blas'):
        for _ in range(C['bootstrap']//250):
            w=rng.multinomial(len(count),cnt/cnt.sum(),size=250)
            t=w@gr;chunks.append(t[:,1:]/t[:,:1])
    draws=np.concatenate(chunks)
    assert len(draws)==C['bootstrap']
    for j,r in enumerate(keys):
        r.update(**notation(draws[:,j]),negative_groups=int((x[:,j]<0).sum()),positive_groups=int((x[:,j]>0).sum()),
                 discordant_groups=int((flags[j]>0).sum()))
    return transitions,keys

if __name__=='__main__':
    logconfig()
    with ProcessPoolExecutor(12) as pool:
        results=list(pool.map(one,[(d,c) for d in C['external'] for c in range(5)]))
    table(OUT/'transitions.csv',[t for a,b in results for t in a])
    changes=[t for a,b in results for t in b]
    table(OUT/'transition-deltas.csv',changes)
    metrics(**{t['dataset']+'_ly_to_neu_delta':t['delta'] for t in changes if t['model']=='bloom' and t['alt']=='nn' and t['truth']=='LY' and t['predicted']=='NEU'})

