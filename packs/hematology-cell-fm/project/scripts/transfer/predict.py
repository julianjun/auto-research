"""Apply frozen heads and exact standardized source cosine NN. Never fit on external cells."""
from transfer.heads import *
from concurrent.futures import ProcessPoolExecutor
P=manifest('pbc')
tr=col(P,'split')=='train'
ref_idx=np.where(tr)[0]
D=OUT/'predictions'
D.mkdir(exist_ok=True)

def do(task):
    m,ds=task
    a=feat(m,ds)
    rows=manifest('mf' if ds=='focus' else ds)
    pred={}
    for v in variants(m):
        path=OUT/'heads'/f'{m}-pbc-{v}.npz'
        with np.load(path) as store:
            def load(tag):return {k:store[tag+'_'+k] for k in ('mu','sd','coef','bias')}
            x=project(a,v)
            w=load('five')
            pred[v]=apply(w,x)
            if ds in ('ku','wbc','mf'):
                pred['band-'+v]=apply(load('band'),x).ravel()
            if v==main(m):
                pred['unweighted']=apply(load('unweighted'),x)
                if ds=='ku':pred['sne']=apply(load('sne'),x)
                if ds!='focus':
                    base=project(feat(m,'pbc'),v)[tr]
                    pred['neighbor']=ref_idx[nn(w,base,x)]
                    pred['nn']=labels(P)[pred['neighbor']]
                    assert tr[pred['neighbor']].all()
    n=len(a)
    assert n==(C['focus_stacks']*10 if ds=='focus' else len(rows))
    assert all(len(x)==n and np.isfinite(x).all() for x in pred.values())
    np.savez(D/f'{m}-{ds}.npz',**pred)
    print('predictions',m,ds,len(pred),n)
    return n

if __name__=='__main__':
    logconfig()
    lock=json.loads((OUT/'locked.json').read_text())
    assert sha('src/transfer/heads.py')==lock['heads'] and sha(CFG)==lock['config']
    for p,d in lock['artifacts'].items():assert sha(OUT/p)==d
    tasks=[(m,ds) for m in reversed(C['models']) for ds in C['external']+['focus']]
    with ProcessPoolExecutor(18) as pool:
        for task,d in zip(tasks,pool.map(sha,[OUT/f'{m}-{s}.npy' for m,s in tasks])):
            m,s=task
            assert d==json.loads((OUT/f'{m}-{s}.json').read_text())['sha']
        counts=list(pool.map(do,tasks))
    groups=manifest('mf')
    ix=np.array(sorted((i for i,r in enumerate(groups) if int(r['stack_index'])>=0),key=lambda i:int(groups[i]['stack_index'])))
    best=np.array([int(groups[i]['best']) for i in ix])
    for m in C['models']:
        with np.load(D/f'{m}-focus.npz') as x,np.load(D/f'{m}-mf.npz') as y:
            a=x[main(m)].reshape(-1,10,5)[np.arange(len(ix)),best]
            b=y[main(m)][ix]
            print('best-plane recheck max logit diff',m,np.abs(a-b).max())
            assert (a.argmax(1)==b.argmax(1)).all()
    save(OUT/'prediction-index.json',{p.name:sha(p) for p in D.glob('*.npz')})
    metrics(predictions=sum(counts),branches=len(tasks))

