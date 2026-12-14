"""Natural geometry and measured focal planes only. Matches preserve stack and slide IDs."""
from transfer.results import *

def geometry(ds):
    rows=manifest(ds);g=col(rows,'group');y=labels(rows)
    preds={m:get(ds,m)[main(m)].argmax(1) for m in C['models']}
    results=[];diffs=[]
    for field in ('area','offset'):
        x=np.array([float(r[field]) if r[field] else np.nan for r in rows])
        edges=C['geometry_'+field]; idx=np.digitize(x,edges)-1
        for j,(l,h) in enumerate(zip(edges[:-1],edges[1:])):
            mask=idx==j
            if not mask.any():
                results.append(dict(dataset=ds,field=field,lower=l,upper=h,n=0,model='all'))
                continue
            yy=y[mask];gr=group_index(g[mask])
            pr=np.stack([v[mask] for v in preds.values()],axis=1)
            hits=(pr==yy[:,None]).astype(int)
            cnt=sums(gr,np.ones(len(yy)))
            chunks=[]
            for w in weights(len(cnt)):
                chunks.append((w@sums(gr,hits))/(w@cnt)[:,None])
            samples=np.concatenate(chunks)
            f=boot_f1(yy,g[mask],pr) if len(np.unique(yy))==5 and min(len(set(gr[yy==k])) for k in range(5))>=5 else None
            for i,m in enumerate(preds):
                st=report(yy,pr[:,i]);rec=st.pop('recall')
                results.append(dict(dataset=ds,model=m,field=field,lower=l,upper=h,n=len(yy),groups=len(cnt),invalid=int(np.isnan(x).sum()),
                    counts=json.dumps(np.bincount(yy,minlength=5).tolist()),recall=rec,accuracy=hits[:,i].mean(),**notation(samples[:,i]),
                    f1=st['f1'] if f is not None else '',f1_lo=ci(f[:,i])[0] if f is not None else '',
                    f1_hi=ci(f[:,i])[1] if f is not None else '',confusion=st['confusion']))
        # A priori fixed tails. Stratify by true label to show composition effects.
        left=np.isfinite(x)&(x<edges[1]);right=np.isfinite(x)&(x>=edges[2])
        for label in ['all']+CL:
            chosen=y>=0 if label=='all' else y==CL.index(label)
            a=left&chosen;b=right&chosen
            if min(len(set(g[a])),len(set(g[b])))<5:continue
            good=np.column_stack([v==y for v in preds.values()])
            gi=group_index(g)
            num=sums(gi,np.column_stack([good*a[:,None],good*b[:,None]]).astype(float))
            den=sums(gi,np.column_stack([a,b]).astype(float))
            samples=[]
            for w in weights(len(num)):
                d=w@den; valid=(d>0).all(1)
                z=(w@num)[valid].reshape(-1,2,len(preds))/d[valid,:,None]
                samples.append(z[:,1]-z[:,0])
            draws=np.concatenate(samples)
            for i,m in enumerate(preds):
                diffs.append(dict(dataset=ds,model=m,field=field,cell=label,n_lower=a.sum(),n_upper=b.sum(),
                    change_high_minus_low=good[b,i].mean()-good[a,i].mean(),valid_draws=len(draws),**notation(draws[:,i])))
    return results,diffs

def focus():
    rows=manifest('mf')
    sampled=sorted([r for r in rows if int(r['stack_index'])>=0],key=lambda r:int(r['stack_index']))
    assert len(sampled)==C['focus_stacks']
    best=col(sampled,'best').astype(int)
    g=col(sampled,'group');y=labels(sampled)
    allpred=np.stack([get('focus',m)[main(m)].argmax(1).reshape(-1,10) for m in C['models']],axis=-1)
    ref=allpred[np.arange(len(best)),best]
    delta=np.arange(10)[None,:]-best[:,None]
    out=[];diffs=[]
    for distance in range(10):
        i,z=np.where(abs(delta)==distance)
        if not len(i):continue
        gr=group_index(g[i]);n=gr.max()+1
        changed=allpred[i,z]!=ref[i]
        wrong=ref[i]!=y[i,None];newwrong=allpred[i,z]!=y[i,None]
        fixed=wrong&~newwrong;broken=~wrong&newwrong
        net=broken.astype(int)-fixed.astype(int)
        copies=sums(gr,np.ones(len(i)))
        v=sums(gr,np.column_stack([changed,net]).astype(float))
        samples=np.concatenate([(w@v)/(w@copies)[:,None] for w in weights(n)])
        flips,effects=np.split(samples,2,axis=1)
        for j,m in enumerate(C['models']):
            out.append(dict(model=m,distance=distance,observations=len(i),stacks=len(np.unique(i)),slides=n,reference_acc=1-wrong[:,j].mean(),
                focus_acc=1-newwrong[:,j].mean(),flip=changed[:,j].mean(),flip_lo=ci(flips[:,j])[0],flip_hi=ci(flips[:,j])[1],
                fixed=fixed[:,j].sum(),broken=broken[:,j].sum(),net_loss=net[:,j].mean(),**notation(effects[:,j])))
        for m,q in pairs():
            j=C['models'].index(m);l=C['models'].index(q)
            diffs.append(dict(model=m,against=q,distance=distance,delta_loss=(net[:,j]-net[:,l]).mean(),**notation(effects[:,j]-effects[:,l])))
    print('focus sampled slides',len(set(g)),'reference plane histogram',np.bincount(best,minlength=10))
    table(OUT/'focus-results.csv',out);table(OUT/'focus-deltas.csv',diffs)
    return {r['model']+'_loss_d1':r['net_loss'] for r in out if r['distance']==1}

if __name__=='__main__':
    logconfig()
    with ProcessPoolExecutor(3) as pool:
        f=pool.submit(focus)
        results=list(pool.map(geometry,['cy','mf']))
        table(OUT/'geometry.csv',results[0][0]+results[1][0])
        table(OUT/'geometry-deltas.csv',results[0][1]+results[1][1])
        metrics(**f.result())

