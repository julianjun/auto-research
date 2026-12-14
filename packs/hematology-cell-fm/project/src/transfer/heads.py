"""Source-only fits. Balanced logistic regression with fixed source development selection."""
from transfer.common import *
import warnings
from sklearn.preprocessing import StandardScaler,normalize
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import f1_score,roc_auc_score
from sklearn.exceptions import ConvergenceWarning
warnings.simplefilter('error',ConvergenceWarning)

def col(rows,k):
    return np.array([r[k] for r in rows])

def labels(rows):
    return np.array([CL.index(x) for x in col(rows,'label')])

def variants(m,cc=False):
    if m not in VIT:return ['pre']
    return [str(i)+'.'+t for i in C['vit_layers'] for t in (['cls','mean','concat','nuc','cyto','regions'] if cc else C['readouts'])]

def main(m):
    return '12.cls' if m in VIT else 'pre'

def feat(m,ds):
    p=OUT/f'{m}-{ds}.npy'
    metadata=json.loads(p.with_suffix('.json').read_text())
    src={'ccrop':'pbc','focus':'mf'}.get(ds,ds)
    assert metadata['manifest']==sha(OUT/(src+'.csv'))
    return np.load(p,mmap_mode='r')

def project(a,v):
    if v=='pre':return a
    i,s=v.split('.')
    b=a[:,C['vit_layers'].index(int(i))]
    if s=='concat':return b[:,:2].reshape(len(a),-1)
    if s=='regions':return b[:,2:4].reshape(len(a),-1)
    return b[:,{'cls':0,'mean':1,'nuc':2,'cyto':3}[s]]

def fit(X,y,tr,dev,cs=None,weighted=True):
    scale=StandardScaler().fit(X[tr].astype(float))
    x=scale.transform(X.astype(float))
    xt=x[tr];yt=y[tr]
    assert np.array_equal(np.unique(yt),np.arange(len(np.unique(yt))))
    best=None;curve=[]
    for c in (cs or C['C']):
        lr=LogisticRegression(solver='lbfgs',tol=C['tol'],max_iter=C['max_iter'],C=c,l1_ratio=0,
                              class_weight='balanced' if weighted else None,random_state=42)
        lr.fit(xt,yt)
        f=float(f1_score(y[dev],lr.predict(x[dev]),average='macro',zero_division=0))
        curve.append((c,f,int(lr.n_iter_.max())))
        if best is None or f>best[0]:best=(f,lr)
    f,lr=best
    model=dict(mu=scale.mean_,sd=scale.scale_,coef=lr.coef_,bias=lr.intercept_)
    pred=apply(model,X[dev])
    np.testing.assert_allclose(pred,lr.decision_function(x[dev]).reshape(pred.shape),rtol=1e-6,atol=1e-6)
    return model,dict(selected=lr.C,dev_f1=f,curve=json.dumps(curve))

def apply(model,X):
    return ((X-model['mu'])/model['sd'])@model['coef'].T+model['bias']

def nn(model,ref,target):
    def norm(x):return normalize((x-model['mu'])/model['sd'])
    a=norm(ref);b=norm(target)
    return np.concatenate([np.argmax(b[i:i+512]@a.T,axis=1) for i in range(0,len(b),512)])

def binary(rows):
    nuc=col(rows,'nucleus_shape')
    typ=col(rows,'label')
    return {
      'band':((typ=='NEU')&np.isin(nuc,['unsegmented-band','segmented-bilobed','segmented-multilobed']),(nuc=='unsegmented-band').astype(int)),
      'vacuole':(typ=='MO',(col(rows,'cytoplasm_vacuole')=='yes').astype(int)),
      'eo-lobes':((typ=='EO')&np.isin(nuc,['segmented-bilobed','segmented-multilobed']),(nuc=='segmented-multilobed').astype(int)),
      'size':(typ=='NEU',(col(rows,'cell_size')=='big').astype(int))}

