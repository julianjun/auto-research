from bloom_audit.mil import *
from bloom_audit.report import *
from concurrent.futures import ProcessPoolExecutor
note()
def mix(h,z,signs):
    v,w=z.unbind(-1)
    a=w[:,:,0].softmax(-1)
    d=(v[:,:,1]-v[:,:,2])/2
    ordinary=torch.stack([(a*d).sum(-1).square(),(a*d).square().sum(-1)],-1)
    def switch(u):
        return torch.cat((u[:,:,1:],torch.where(signs,u[:,:,1:2],u[:,:,2:3]),torch.where(signs,u[:,:,2:3],u[:,:,1:2])),2)
    values=switch(v);weight=switch(w).softmax(-1)
    # Use the same sign assignment for frozen and re-estimated attention.
    prob=torch.stack([(values*weight).sum(-1).sigmoid(),(values*a.unsqueeze(2)).sum(-1).sigmoid()],2)
    return prob,ordinary
@torch.inference_mode()
def job(args):
    var,s=args
    outs={};ana=[]
    for dose,keys in [('low',['clean','p','m']),('high',['clean','pp','mm'])]:
        if dose=='high' and var!='cls-att':continue
        for f in range(5):
            h=head(name,var,s,f)
            keep=np.unique(bags[82:])
            # Independent instance score and class evidence permit recombination before softmax.
            z=torch.zeros((len(data['p']),3,2))
            for j,k in enumerate(keys):
                comp=h.components(h.select(h.standardize(data[k][keep])))
                z[keep,j]=torch.stack(comp,-1)
            for c,r in groups(m):
                if c=='nested':continue
                tmp=z[bags[r]].transpose(2,3).double()
                for k in [1,8,32] if dose=='low' else [32]:
                    P,O=mix(h,tmp[...,:k,:],signs[r,...,:k])
                    if k==1:assert torch.allclose(P[:,:,:,0:2].mean(-1),P[:,:,:,2:].mean(-1),rtol=0,atol=1e-12)
                    if 'mean' in var:assert (P[:,:,0]-P[:,:,1]).abs().max()<1e-10
                    tag=(dose,c,k)
                    if tag not in outs:outs[tag]=np.zeros_like(P.numpy())
                    outs[tag]+=P.numpy()/5
                    ana.append(dict(model=name,variant=var,seed=s,fold=f,dose=dose,cohort=c,bag=k,shared=float(O[...,0].mean()),independent=float(O[...,1].mean())))
    return var,s,outs,ana
stats=[];pairs=[];patients=[];theory=[];summary={};quality=[];reality=[]
for name in C['models']:
    m,data=dataset(name,keys=['clean','p','m','pp','mm','clip'])
    bags,y,fold=indices(m);base=np.load(W/f'clean-{name}.npz')
    signs=torch.as_tensor(np.random.default_rng(seed+1).integers(0,2,(len(y),8,32,32),dtype=np.int8).astype(bool))
    results=defaultdict(dict)
    with ProcessPoolExecutor(5) as pool:
        for var,s,outs,a in pool.map(job,[(v,s) for v in primary for s in C['seed']]):
            theory.extend(a)
            for tag,out in outs.items():results[var,*tag][s]=out
    for (v,d,c,k),sub in results.items():
        z=np.stack([sub[s] for s in C['seed']],1)
        assert np.isfinite(z).all()
        for g in ([c,'nested'] if c=='hehr' else [c]):
            r=dict(groups(m))[g];mask=np.isin(dict(groups(m))[c],r)
            yy=y[r];p=z[mask];ref=base[f'{c}-{v}-{k}'][mask]
            info=dict(model=name,cohort=g,variant=v,dose=d,bag=k)
            S=p[:,:,:,0,:2];I=p[:,:,:,0,2:]
            SF=p[:,:,:,1,:2];IF=p[:,:,:,1,2:]
            if k==1:
                assert np.max(abs(np.mean(S,3)-np.mean(I,3)))<1e-11
            delta={}
            for cond,u in [('clean',ref),('shared',S),('independent',I),('fixed_shared',SF),('fixed_independent',IF),('plus',S[...,0]),('minus',S[...,1])]:
                rec,l,q=summarize(u,yy,ref)
                stats.append(dict(**info,condition=cond,**rec))
                delta[cond]=l
                if v=='cls-att' and k==32:
                    for i,j in enumerate(r):patients.append(dict(**info,condition=cond,case=m['pat'][j]['id'],label=y[j],prob=q[i],loss=l[i],threshold_miss_fraction=float((u[i]<.5).mean()) if yy[i] else '',wrong_fraction=float(((u[i]>=.5)!=yy[i]).mean())))
            for a,b,x,t in [('shared','independent',S,I),('fixed_shared','fixed_independent',SF,IF),('shared','clean',S,ref),('independent','clean',I,ref)]:
                rec=diff(dict(**info,left=a,right=b),yy,x,t);pairs.append(rec)
                if v=='cls-att' and k==32 and d=='low' and a=='shared' and b=='independent' and g!='nested':
                    print('primary',rec)
                    summary[name+'_'+g]=rec['effect']
            extra=delta['shared']-delta['independent']-delta['fixed_shared']+delta['fixed_independent']
            pairs.append(dict(**info,left='free_delta',right='fixed_delta',**interval(extra,strat(yy))))
            if k==32 and v=='cls-att' and d=='low':
                np.savez(W/f'signs-{name}-{g}.npz',shared=S,independent=I,clean=ref)
    if name=='bloom':
        for c,r in groups(m):
            x=data['clip'][bags[r]].numpy().mean((1,2))
            for i,t in enumerate(['plus','minus','double_plus','double_minus']):
                quality.append(dict(cohort=c,condition=t,mean=x[:,i].mean(),median=np.median(x[:,i]),maximum=x[:,i].max()))
    del data
# Same-cell-type split-half comparison with each eligible patient weighted once per stratum.
rng=np.random.default_rng(seed+31)
for cohort in ['train','time']:
    for label in [0,1]:
        pp=[p for p in m['pat'] if p['cohort']==cohort and p['y']==label]
        kinds=sorted({m['rows'][i]['kind'] for p in pp for i in p['idx']}-{'conflict','unknown'})
        for kind in kinds:
            halves=[]
            for p in pp:
                a=np.array([m['rows'][i]['color'] for i in p['idx'] if m['rows'][i]['kind']==kind and m['rows'][i]['color'] is not None])
                if len(a)<8:continue
                b=rng.permutation(a)
                halves.append([np.median(z,0) for z in np.array_split(b,2)])
            row=dict(cohort=cohort,label=label,kind=kind,total=len(pp),eligible=len(halves))
            if len(halves)>1:
                a,b=np.stack(halves,1)
                q=np.linalg.norm(a[:,None]-b[None],axis=-1)
                row.update(within=q.diagonal().mean(),across=q[~np.eye(len(q),dtype=bool)].mean())
            reality.append(row)
for filename,v in [('paired',pairs),('scores',stats),('patients',patients),('fixed-logit',theory),('clipping',quality),('split-half',reality)]:table(E/(filename+'.csv'),v)
metrics(**summary)
rows=[]
for key1,key2,label in [('shared','independent','重算权重'),('fixed_shared','fixed_independent','锁住权重'),('free_delta','fixed_delta','重分配的额外变化'),('shared','clean','共同偏色减原图'),('independent','clean','独立偏色减原图')]:
    rows.append([label,*[round(r['effect']*1e6,5) for r in pairs if r['bag']==32 and r['variant']=='cls-att' and r['dose']=='low' and r['cohort']!='nested' and r['left']==key1 and r['right']==key2]])
panel('同样的偏色一起出现，损失会增加吗？','Brier 差 × 100 万','',['Bloom 时间','Bloom 跨库','DINOv2 时间','DINOv2 跨库'],rows,'前两行是共同减独立。正值表示共同偏色更差。轻偏不到一个灰阶，模拟成像压力，未证明真实染色致错。','main')
