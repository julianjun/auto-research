"""Internal exploratory endpoints. Conditional attributes, matched views and bootstrap differences."""
from transfer.heads import *
from transfer.stats import *
from concurrent.futures import ProcessPoolExecutor

P=manifest('pbc')
t=col(P,'split')=='train';d=~t
g=col(P,'group')
Y=labels(P)
H=OUT/'heads'

def auc_boot(y,score,groups):
    # Sorted pair counting with half credit for ties. Multiplicities travel with source cluster.
    ix=group_index(groups)
    order=np.argsort(score)
    neg=y==0
    _,uniq=np.unique(score,return_inverse=True)
    starts=np.r_[0,1+np.flatnonzero(np.diff(uniq[order]))]
    blocks=[]
    for w in weights(ix.max()+1):
        ww=w[:,ix[order]]
        nn=np.add.reduceat(ww*neg[order],starts,axis=1)
        pp=np.add.reduceat(ww*y[order],starts,axis=1)
        numer=(pp*(nn.cumsum(axis=1)-.5*nn)).sum(axis=1)
        den=nn.sum(1)*pp.sum(1)
        assert (den>0).all()
        blocks.append(numer/den)
    return np.concatenate(blocks)

def binary_readout(task):
    m,s,v=task
    out=[]
    with np.load(H/f'{m}-{s}-{v}.npz') as h:
        for name,(mask,y) in binary(P).items():
            test=mask&d
            a=y[test];score=h[name+'_dev'].ravel();pred=(score>0).astype(int)
            f=boot_f1(a,g[test],pred[:,None],2)[:,0]
            auc=auc_boot(a,score,g[test])
            row=dict(model=m,view=s,readout=v,task=name,n=len(a),positive=int(a.sum()),auc=roc_auc_score(a,score),
                     auc_lo=ci(auc)[0],auc_hi=ci(auc)[1],**report(a,pred,2),**notation(f))
            out.append((row,f,auc))
    return out

def priors(m):
    out=[]
    with np.load(H/f'{m}-pbc-{main(m)}.npz') as h:
        for name in list(P[0])[7:]:
            values,y=np.unique(col(P,name),return_inverse=True)
            score=h[name+'_dev']
            pred=score.argmax(1) if score.shape[1]>1 else (score[:,0]>0).astype(int)
            default=np.array([np.bincount(y[(Y==c)&t]).argmax() for c in range(5)])[Y[d]]
            for c in [-1,0,1,2,3,4]:
                mask=np.ones(d.sum(),bool) if c<0 else Y[d]==c
                a,b,truth=pred[mask],default[mask],y[d][mask]
                gain=(a==truth).astype(float)-(b==truth)
                ix=group_index(g[d][mask])
                data=sums(ix,np.column_stack([gain,np.ones(len(ix))]))
                draws=ratio_boot(data[:,:1],data[:,1:]).ravel()
                out.append(dict(model=m,task=name,cell='all' if c==-1 else CL[c],n=len(truth),
                      accuracy=(a==truth).mean(),class_prior=(b==truth).mean(),gain=gain.mean(),**notation(draws),
                      dev_classes=len(np.unique(truth)),macro_f1=f1_score(truth,a,average='macro',zero_division=0),
                      prior_macro_f1=f1_score(truth,b,average='macro',zero_division=0)))
    return out

if __name__=='__main__':
    logconfig()
    lock=json.loads((OUT/'locked.json').read_text())
    for p,digest in lock['artifacts'].items():assert sha(OUT/p)==digest
    tasks=[(m,s,v) for m in C['models'] for s in (['pbc','ccrop'] if m in VIT else ['pbc']) for v in variants(m,s=='ccrop')]
    with ProcessPoolExecutor(16) as pool:
        stats=[x for sub in pool.map(binary_readout,tasks) for x in sub]
        prior=[x for sub in pool.map(priors,C['models']) for x in sub]
    table(OUT/'attribute-prior.csv',prior)
    table(OUT/'morphology.csv',[r for r,_,_ in stats])
    idx={(r['model'],r['view'],r['readout'],r['task']):(r,f,a) for r,f,a in stats}
    comparisons=[]
    for (m,s,v,k),(r,f,a) in idx.items():
        refs=[('dino',s,v if m in VIT else '12.cls'),(m,s,main(m))]
        if s=='ccrop':
            layer=v.split('.')[0]
            refs.extend([(m,s,layer+'.cls'),(m,s,layer+'.concat'),(m,'pbc','12.cls')])
        for mm,ss,vv in dict.fromkeys(refs):
            if (m,s,v)==(mm,ss,vv):continue
            rr,ff,aa=idx[mm,ss,vv,k]
            comparisons.append(dict(model=m,view=s,readout=v,task=k,against=mm,against_view=ss,against_readout=vv,
                d_auc=r['auc']-rr['auc'],auc_lo=ci(a-aa)[0],auc_hi=ci(a-aa)[1],
                d_f1=r['f1']-rr['f1'],**notation(f-ff)))
    table(OUT/'morphology-deltas.csv',comparisons)
    primary={k:idx['bloom','pbc','12.cls',k][0]['auc'] for k in binary(P)}
    print('DinoBloom-S dev AUROC',primary)
    metrics(**primary)

