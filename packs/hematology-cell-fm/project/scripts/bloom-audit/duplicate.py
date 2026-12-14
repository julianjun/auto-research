from bloom_audit.mil import *
from bloom_audit.report import *
note()
out=[];stat=[];summary={}
@torch.no_grad()
def run(name):
    m,data=dataset(name,keys=['clean'])
    x=data['clean']
    for v in ('cls-att','cls-mean','patch-att','patch-mean'):
        heads={(s,f):head(name,v,s,f) for s in C['seed'] for f in range(5)}
        for i,p in enumerate(m['pat'][:106]):
            rng=np.random.default_rng(seed+i)
            fs=list(range(5)) if i>=82 else [p['fold']]
            # All byte-unique signed contents, including near duplicates for this dedicated audit.
            raw=p['raw'];clean=np.array([j for j in raw if m['rows'][j]['s']])
            n=np.array([m['rows'][j]['s']+m['rows'][j]['u'] for j in clean])
            u=np.array([m['rows'][j]['u']>0 for j in clean])
            sets=dict(unique=clean,double=np.tile(clean,2),permuted=rng.permutation(clean),actual=np.repeat(clean,n),shuffled=np.repeat(clean,rng.permutation(n)),added=np.asarray(raw))
            prob={}
            for k,seq in sets.items():
                a=x[seq]
                assert torch.isfinite(a).all()
                prob[k]=np.array([float(heads[s,f].predict(a)) for s in C['seed'] for f in fs])
            invariant=max(abs(prob[t]-prob['unique']).max() for t in ['double','permuted'])
            assert invariant<=1e-5
            avg={k:q.mean() for k,q in prob.items()}
            out.append(dict(model=name,var=v,cohort=p['cohort'],case=p['id'],label=p['y'],nsigned=len(clean),nmore=len(raw)-len(clean),unequal=int(n.max()!=n.min()),partial=int(u.any() and not u.all()),sanity=invariant,**avg,delta=avg['actual']-avg['unique'],diff_added=avg['added']-avg['unique']))
    for v in primary:
        for c in ['train','time']:
            rr=[r for r in out if r['model']==name and r['var']==v and r['cohort']==c]
            y=np.array([r['label'] for r in rr])
            a=np.array([r['unique'] for r in rr])
            for k in ['double','permuted','actual','shuffled','added']:
                b=np.array([r[k] for r in rr])
                ch=np.abs(b-a)
                stat.append(dict(model=name,var=v,cohort=c,kind=k,unequal=sum(r['unequal'] for r in rr),partial=sum(r['partial'] for r in rr),maxabs=ch.max(),flips=int(((a>=.5)!=(b>=.5)).sum()),**interval(ch,strat(y))))
    summary[name+'_max']=max(r['sanity'] for r in out if r['model']==name)
    summary[name+'_time']=max(abs(r['delta']) for r in out if r['model']==name and r['cohort']=='time' and r['var']=='cls-att')
for name in C['models']:run(name)
print(summary)
metrics(**summary)
table(E/'multiplicity.csv',out);table(E/'effects.csv',stat)
table(E/'partial.csv',[r for r in out if r['partial']])
panel('重复图会给患者分数多大影响？','最大绝对概率变化','百分点',['Bloom 开发','Bloom 时间','DINOv2 开发','DINOv2 时间'],[[title,*[round(r['maxabs']*100,6) for r in stat if r['var']=='cls-att' and r['kind']==k]] for k,title in [('double','整袋两份'),('permuted','只改顺序'),('actual','按原包次数'),('shuffled','打乱次数'),('added','补独有新图')]],'只用签发图训练的固定 CLS 注意力头。最后一行改变了图像集合。开发组用各自留出折，时间组用五折。')
