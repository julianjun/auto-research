"""Paired, nonparametric group bootstrap. Index sequences shared across all methods."""
from transfer.common import *
from sklearn.metrics import roc_auc_score, f1_score,confusion_matrix

def ci(x):
    return [float(v) for v in np.quantile(x,[.025,.975])]

def notation(x):
    l,h=ci(x)
    return dict(lo=l,hi=h)

def group_index(groups):
    return np.unique(groups,return_inverse=True)[1].ravel()

def sums(g,x):
    out=np.zeros((g.max()+1,)+x.shape[1:],dtype=x.dtype)
    np.add.at(out,g,x)
    return out

def weights(n,b=None,rng=None):
    if rng is None:rng=np.random.default_rng(C['seed'])
    remaining=C['bootstrap'] if b is None else b
    while remaining:
        k=min(remaining,512 if n<5000 else 128)
        a=rng.integers(0,n,(k,n))
        yield np.bincount((a+n*np.arange(k)[:,None]).ravel(),minlength=k*n).reshape(k,n)
        remaining-=k

def boot_f1(y,groups,pred,k=5):
    # columns represent methods, identical cells travel together
    g=group_index(groups)
    eye=np.eye(k,dtype=np.float32)
    gt=sums(g,eye[y])
    p=eye[pred]
    stats=np.concatenate((gt,sums(g,p).reshape(len(gt),-1),sums(g,p*eye[y,None,:]).reshape(len(gt),-1)),axis=1)
    cnt=0;parts=[]
    if np.any(gt.sum(0)==0):raise ValueError('missing class')
    rng=np.random.default_rng(C['seed'])
    while cnt<C['bootstrap']:
        for w in weights(len(gt),C['bootstrap']-cnt,rng):
            v=w.astype('f')@stats
            v=v[(v[:,:k]>0).all(1)]
            pred_n,tp=np.split(v[:,k:].reshape(len(v),2*pred.shape[1],k),2,axis=1)
            parts.append((2*tp/(v[:,:k,None].transpose(0,2,1)+pred_n)).mean(2,dtype=float))
        new=sum(map(len,parts))
        cnt=new
        if cnt<C['bootstrap']:print('bootstrap missing true label, resample',C['bootstrap']-cnt)
    return np.vstack(parts)

def group_means_ci(a):
    return np.concatenate([w@a/len(a) for w in weights(len(a))])

def ratio_boot(num,den):
    chunks=[]
    for w in weights(len(num)):
        d=w@den
        chunks.append(np.divide(w@num,d,out=np.full(d.shape,np.nan),where=d>0))
    return np.vstack(chunks)

def report(y,p,k=5):
    cm=confusion_matrix(y,p,labels=np.arange(k))
    tp=np.diag(cm)
    r=tp/np.maximum(cm.sum(1),1);pr=tp/np.maximum(cm.sum(0),1)
    f1=float((2*tp/np.maximum(cm.sum(0)+cm.sum(1),1)).mean())
    assert abs(f1-f1_score(y,p,labels=np.arange(k),average='macro',zero_division=0))<1e-9
    return dict(f1=f1,bal_acc=r.mean(),acc=float((y==p).mean()),recall=json.dumps(r.tolist()),precision=json.dumps(pr.tolist()),confusion=json.dumps(cm.tolist()))

