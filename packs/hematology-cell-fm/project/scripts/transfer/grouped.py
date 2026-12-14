"""Preserve whole prediction rows and each original subtype in the permutation control."""
from transfer.results import *
from scipy.stats import rankdata

def rank_summary(ds,rows,score,pos,neg,task):
    use=pos|neg
    group=col(rows,'group')
    y=pos[use].astype(int);g=group[use]
    s=np.stack([v[use] for v in score.values()],axis=1)
    idx=group_index(g)
    a=[];coverage=[];contributions=[]
    for ix in range(idx.max()+1):
        mask=idx==ix; n=y[mask].sum(); k=mask.sum()-n
        if min(n,k)==0:continue
        ranks=rankdata(s[mask],axis=0,method='average')
        area=(ranks[y[mask]==1].sum(axis=0)-n*(n+1)/2)/(n*k)
        a.append(area);coverage.append((n,k))
        contributions.append(dict(group=g[mask][0],positive=n,negative=k,**{m:area[i] for i,(m,v) in enumerate(score) if v==main(m)}))
    table(OUT/f'group-{ds}-{task}.csv',contributions)
    a=np.stack(a);point=a.mean(axis=0)
    draws=group_means_ci(a)
    print('coverage',ds,task,'rows',len(g),'groups both',len(a),'mean AUC',point[[v==main(m) for m,v in score]])
    pred=(s>0).astype(int)
    b=boot_f1(y,g,pred,2)
    record=[];delta=[]
    for i,(m,v) in enumerate(score):
        st=report(y,pred[:,i],2)
        record.append(dict(dataset=ds,task=task,model=m,readout=v,primary=int(v==main(m)),included=len(g),
                 excluded=len(rows)-len(g),groups_all=len(set(group)),groups_paired=len(a),groups_outside=len(set(group))-len(a),
                 n_paired=int(np.sum(coverage)),positive=int(y.sum()),negative=int((1-y).sum()),
                 paired_auc=point[i],**notation(draws[:,i]),pooled_auc=roc_auc_score(y,s[:,i]),
                 f1_lo=ci(b[:,i])[0],f1_hi=ci(b[:,i])[1],**st))
    for m,q in pairs():
        for v,u in [(main(m),main(q))]+([(w,w) for w in variants(m) if w!=main(m)] if m in VIT and q in VIT else []):
            i=list(score).index((m,v));j=list(score).index((q,u))
            diff=a[:,i]-a[:,j]
            delta.append(dict(dataset=ds,task=task,model=m,readout=v,against=q,against_readout=u,
                delta=diff.mean(),**notation(draws[:,i]-draws[:,j]),wins=int((diff>0).sum()),ties=int((diff==0).sum()),
                losses=int((diff<0).sum()),delta_f1=record[i]['f1']-record[j]['f1'],f1_lo=ci(b[:,i]-b[:,j])[0],f1_hi=ci(b[:,i]-b[:,j])[1]))
    return record,delta

def composition(ds,rows,p):
    y=labels(rows);g=group_index(col(rows,'group'));sub=col(rows,'raw')
    n=g.max()+1
    size=np.bincount(g)
    truth=np.bincount(g*5+y,minlength=n*5).reshape(n,5)
    def tv(idx):
        # All methods receive the same permutation, including discordant errors.
        counts=np.stack([np.bincount(g*5+pred[idx],minlength=n*5).reshape(n,5) for pred in p],axis=1)
        return np.abs(counts-truth[:,None,:]).sum(2)/(2*size[:,None])
    obs=tv(np.arange(len(g)))
    strata=[np.where(sub==c)[0] for c in np.unique(sub)]
    rng=np.random.default_rng(C['seed'])
    perm=[]
    for i in range(C['permute']):
        ix=np.empty(len(g),dtype=int)
        for q in strata:ix[q]=rng.permutation(q)
        if i==0:
            assert (sub==sub[ix]).all() and (np.sort(ix)==np.arange(len(g))).all()
            for pred in p:assert np.array_equal(confusion_matrix(y,pred),confusion_matrix(y,pred[ix]))
        perm.append(tv(ix))
    perm=np.stack(perm);null=perm.mean(0);null_dist=perm.mean(1)
    extra=obs-null
    draws=group_means_ci(extra)
    obs_b=group_means_ci(obs)
    records=[];contrasts=[]
    for j,m in enumerate(C['models']):
        r=obs[:,j]; d=extra[:,j]
        loo=(d.sum()-d)/(n-1)
        records.append(dict(dataset=ds,model=m,n=n,observed=r.mean(),observed_lo=ci(obs_b[:,j])[0],observed_hi=ci(obs_b[:,j])[1],
                  null=null[:,j].mean(),null_lo=ci(null_dist[:,j])[0],null_hi=ci(null_dist[:,j])[1],
                  excess=d.mean(),**notation(draws[:,j]),positive_groups=(d>0).sum(),loo_min=loo.min(),loo_max=loo.max(),
                  p_upper=(1+int((null_dist[:,j]>=r.mean()).sum()))/(C['permute']+1)))
    for m,q in pairs():
        j=C['models'].index(m);l=C['models'].index(q)
        contrasts.append(dict(dataset=ds,model=m,against=q,delta_tv=(obs[:,j]-obs[:,l]).mean(),
              tv_lo=ci(obs_b[:,j]-obs_b[:,l])[0],tv_hi=ci(obs_b[:,j]-obs_b[:,l])[1],
              delta_excess=(extra[:,j]-extra[:,l]).mean(),**notation(draws[:,j]-draws[:,l])))
    np.savez(OUT/f'composition-{ds}.npz',observed=obs,expected=null,null_dist=null_dist,n=size,groups=np.unique(col(rows,'group')))
    return records,contrasts

def one(ds):
    rows=manifest(ds);y=labels(rows);sub=col(rows,'sub')
    scores={};bands={};p=[]
    for m in C['models']:
        a=get(ds,m)
        p.append(a[main(m)].argmax(1))
        for v in variants(m):
            scores[m,v]=a[v][:,2]-a[v][:,4]
            bands[m,v]=a['band-'+v]
    r1,d1=rank_summary(ds,rows,scores,y==2,y==4,'ly-neu')
    r2,d2=rank_summary(ds,rows,bands,sub=='BNE',sub=='SNE','band')
    v,w=composition(ds,rows,p)
    return r1+r2,d1+d2,v,w

if __name__=='__main__':
    logconfig()
    with ProcessPoolExecutor(3) as pool:results=list(pool.map(one,['ku','wbc','mf']))
    for j,name in enumerate(['ordering','ordering-deltas','composition','composition-deltas']):
        table(OUT/(name+'.csv'),[x for part in results for x in part[j]])
    metrics(**{x['dataset']+'_tv_excess':x['excess'] for part in results for x in part[2] if x['model']=='bloom'})

