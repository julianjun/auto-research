from bloom_audit.base import *
from sklearn.metrics import roc_auc_score
def panel(title,label,unit,cols,rows,caption,priority='normal'):
    save(E/'display.json',dict(priority=priority,title=title,label=label,unit=unit,columns=cols,rows=rows,caption=caption))
def strat(y):
    rng=np.random.default_rng(seed)
    return np.concatenate([rng.choice(np.flatnonzero(y==l),(C['bootstrap'],sum(y==l)),replace=True) for l in sorted(set(y))],1)
def interval(d,b):
    d=np.asarray(d)
    z=d[b].mean(1)
    lo2,lo,hi,hi2=np.quantile(z,[.00625,.025,.975,.99375])
    return dict(effect=d.mean(),lo95=lo,hi95=hi,lo9875=lo2,hi9875=hi2,n=len(d))
def summarize(p,y,ref=None):
    # [patient, seed, bag, optional direction...]
    p=np.asarray(p,dtype=float)
    assert p.shape[0]==len(y) and np.isfinite(p).all()
    u=p.reshape(len(y),-1)
    q=u.mean(1)
    a=q>=.5
    loss=np.square(u-y[:,None]).mean(1)
    # Stratification and individual predictions are deliberately kept distinct.
    out=dict(n=len(y),pos=int(y.sum()),brier=loss.mean(),brier_mean_prob=np.square(q-y).mean(),
        auc=roc_auc_score(y,q),fn=int((~a & (y==1)).sum()),fp=int((a & (y==0)).sum()),
        mean_prob=q.mean(),fn_draws=((u[y==1]<.5).sum(0)).mean(),fp_draws=((u[y==0]>=.5).sum(0)).mean())
    if ref is not None:
        old=ref.reshape(len(y),-1).mean(1)>=.5
        out.update(hurt=int(((a!=y)&(old==y)).sum()),help=int(((a==y)&(old!=y)).sum()),
            new_fn=int(((y==1)&old&~a).sum()),fixed_fn=int(((y==1)&~old&a).sum()))
    return out,loss,q
def groups(m):
    for c in ['time','hehr','nested']:
        yield c,np.array([i for i,p in enumerate(m['pat']) if (p['cohort']==c if c!='nested' else p.get('nested',False))])
def diff(meta,y,p,r):
    _,a,_=summarize(p,y);_,b,_=summarize(r,y)
    result={**meta,**interval(a-b,strat(y))}
    for i,s in enumerate(C['seed']):
        result['s'+str(s)]=float(summarize(p[:,i],y)[0]['brier']-summarize(r[:,i],y)[0]['brier'])
    return result
