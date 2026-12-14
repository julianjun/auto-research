from bloom_audit.mil import *
from bloom_audit.report import *
from concurrent.futures import ProcessPoolExecutor
from scipy.stats import rankdata
note()
def clean_eval(var):
    hlist=[[head(name,var,s,f) for f in range(5)] for s in C['seed']]
    outs={}
    for c,r in groups(m):
        if c=='nested':continue
        for k in ([1,8,32] if var in primary else [32]):
            x=data['mid' if 'mid' in var else 'clean'][bags[r,:,:k]]
            p=torch.stack([torch.stack([h.predict(x,perm(len(r),s+7401)) for h in hs]).mean(0) for s,hs in zip(C['seed'],hlist)],1)
            outs[c,var,k]=p.numpy()
    return outs
def run(var):
    with torch.inference_mode():return clean_eval(var)
def null(p,y):
    r=rankdata(p);pos=y.sum();base=pos*(pos+1)/2
    rng=np.random.default_rng(seed)
    aucs=np.array([(r@rng.permutation(y)-base)/(pos*(len(y)-pos)) for _ in range(C['perm'])])
    return dict(null_auc_mean=aucs.mean(),null_p025=np.quantile(aucs,.025),null_p975=np.quantile(aucs,.975),
                shuffle_ge=(1+sum(aucs>=roc_auc_score(y,p)))/(C['perm']+1))
stats=[];paired=[];people=[];overall={};panelrows=[]
for name in C['models']:
    m,data=dataset(name)
    bags,y,fold=indices(m)
    outs={}
    with ProcessPoolExecutor(5) as pool:
        for results in pool.map(run,variants):outs.update(results)
    np.savez(W/f'clean-{name}.npz',**{f'{c}-{v}-{k}':p for (c,v,k),p in outs.items()})
    for c,r in groups(m):
        subgroup=('hehr' if c=='nested' else c)
        mask=np.isin(dict(groups(m))[subgroup],r)
        def prob(v,k=32):return outs[subgroup,v,k][mask]
        ref=prob('cls-att')
        for v in variants+['constant']:
            for k in ([1,8,32] if v in primary else [32]):
                a=prob(v,k) if v!='constant' else np.full_like(ref,22/82)
                d,loss,q=summarize(a,y[r],ref)
                info=dict(model=name,cohort=c,var=v,bag=k)
                if k==32:d.update(null(q,y[r]))
                stats.append(dict(**info,**d))
                for i,j in enumerate(r):
                    people.append(dict(**info,case=m['pat'][j]['id'],label=y[j],sub=m['pat'][j]['sub'],prob=q[i],loss=loss[i],**{f'p{s}':a[i,u].mean() for u,s in enumerate(C['seed'])}))
        for va,vb in [('cls-att','patch-att'),('cls-mean','patch-mean'),('cls-att','cls-mean'),('patch-att','patch-mean'),('join-att','copy-att'),('join-att','shuffle-att'),('join-att','cls-att'),('midcls-att','midpatch-att')]:
            val=diff(dict(model=name,cohort=c,left=va,right=vb),y[r],prob(va),prob(vb))
            if (va,vb)==('cls-att','patch-att'):
                if c!='nested':overall[name+'_'+c]=val['effect']
                print('clean',val)
            paired.append(val)
        l={v:summarize(prob(v),y[r])[1] for v in primary}
        paired.append(dict(model=name,cohort=c,left='att(C-P)',right='mean(C-P)',**interval(l[primary[0]]-l[primary[1]]-l[primary[2]]+l[primary[3]],strat(y[r]))))
    del data
table(E/'readouts.csv',stats);table(E/'paired.csv',paired);table(E/'patients.csv',people)
metrics(**overall)
for var,title in zip(variants+['constant'],['CLS 加注意力','图块均值加注意力','CLS 加均值','图块均值加均值','CLS 拼图块','CLS 拼自身','CLS 拼异人图块','中层 CLS','中层图块','训练患病率常数']):
    panelrows.append([title,*[round(a['brier'],5) for a in stats if a['var']==var and a['bag']==32 and a['cohort']!='nested']])
panel('只读 CLS，患者判断会损失多少？','Brier，越低越好','',['Bloom 时间','Bloom 跨库','DINOv2 时间','DINOv2 跨库'],panelrows,'时间验证 24 人，跨库 129 人，后者来源参加过 DinoBloom 预训练。每袋 32 张，五折概率平均，患者内损失再平均。','main')
