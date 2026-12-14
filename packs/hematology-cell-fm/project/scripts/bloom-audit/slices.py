"""Trace the primary comparison to individual classes without re-selecting any head."""
from bloom_audit.report import *
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
note()
def folder(i):return next(Path('experiments').glob(f'EXP-{i:03d}-*'))
m=load('mil.json')
def code(p):return key('t023'+p)[:10]
ref=read(folder(54)/'patients.csv')
split=[];trans=[];summary={};allcases=[]
for name in C['models']:
    for c in ('time','hehr','nested'):
        g=[v for v in ref if v['model']==name and v['cohort']==c and v['bag']=='32']
        by={k:{v['case']:v for v in g if v['var']==k} for k in ['cls-att','patch-att','constant','join-att','copy-att','shuffle-att']}
        ids=list(by['cls-att']);y=np.array([int(by['cls-att'][i]['label']) for i in ids])
        sub=np.array([by['cls-att'][i]['sub'] for i in ids])
        rng=np.random.default_rng(seed)
        for i in ids:
            allcases.append(dict(model=name,cohort=c,case=i,sub=by['cls-att'][i]['sub'],truth=by['cls-att'][i]['label'],**{k+'_'+field:by[k][i][field] for k in by for field in ['prob','loss']}))
        for a,b in [('cls-att','patch-att'),('cls-att','join-att')]:
            vals=np.array([[float(by[t][i]['loss']) for i in ids] for t in (a,b)])
            pred=np.array([[float(by[t][i]['prob'])>=.5 for i in ids] for t in (a,b)])
            assert np.all(np.isfinite(vals))
            for label,t in [('APL',y==1),('other AML',y==0)]+([(k,sub==k) for k in sorted(set(sub[y==0]))] if c!='time' else []):
                D=vals[0,t]-vals[1,t]
                q=interval(D,rng.integers(len(D),size=(10000,len(D))))
                u,v=pred[:,t]==y[t]
                row=dict(model=name,cohort=c,first=a,second=b,group=label,first_loss=vals[0,t].mean(),second_loss=vals[1,t].mean(),contribution=D.sum()/len(y),both_ok=(u&v).sum(),first_only=(u&~v).sum(),second_only=(~u&v).sum(),neither=(~u&~v).sum(),**q)
                split.append(row)
                if name=='bloom' and b=='patch-att' and c!='nested':print(c,label,len(D),row['first_loss'],row['second_loss'],q['effect'],row['contribution'],row['first_only'],row['second_only'])
        for variant in by:
            t=by[variant];p=np.array([float(t[i]['prob']) for i in ids]);q=np.array([float(t[i]['loss']) for i in ids])
            assert abs(q.mean()-next(float(r['brier']) for r in read(folder(54)/'readouts.csv') if r['model']==name and r['cohort']==c and r['bag']=='32' and r['var']==variant))<1e-10
            trans.append(dict(model=name,cohort=c,variant=variant,positive=p[y==1].mean(),negative=p[y==0].mean(),pos_loss=q[y==1].mean(),neg_loss=q[y==0].mean(),event=y.mean(),mean_pred=p.mean()))
table(E/'case-pairs.csv',allcases);table(E/'class-loss.csv',split);table(E/'separation.csv',trans)
# Reconcile raw and decodable overlap. Preserve all six initial cases even when a corrupt file had no prediction.
with arch() as z:
    src=defaultdict(Counter);extra=defaultdict(Counter);types=set()
    for n in z.namelist():
        if not n.lower().endswith('.jpg'):continue
        d=hashlib.sha256(z.read(n)).hexdigest()
        sign='/Signed slides/' in n;p=n.split('/')[0]
        if sign:types.add(n.split('/Signed slides/')[1].split('/')[0].strip())
        (src if sign else extra)[code(p)][d]+=1
q=read(folder(56)/'multiplicity.csv')
bad=Counter(code(t['p']) for t in read(folder(58)/'unreadable.csv'))
partial=[]
for p,files in src.items():
    overlap=len(files.keys()&extra[p].keys())
    if 0<overlap<len(files):
        for r in q:
            if r['case']==p and r['var']=='cls-att':
                partial.append(dict(**r,raw_unique=len(files),raw_overlap=overlap,bad=bad[p]))
assert len(partial)==12
table(E/'six-cases.csv',partial)
# Explicitly add training-empty categories as structural zeros.
labels=sorted(types|{'conflict','unknown'});assert len(labels)==23
x=[];counts=[];y=[]
for r in m['pat'][:106]:
    c=Counter(m['rows'][i]['kind'] for i in r['idx'])
    assert set(c)<=set(labels)
    counts.append([c[l] for l in labels])
    x.append([c[l]/len(r['idx']) for l in labels]);y.append(r['y'])
x=StandardScaler().fit(x[:82]).transform(x)
lr=LogisticRegression(C=1,solver='lbfgs',max_iter=3000).fit(x[:82],y[:82])
p=lr.predict_proba(x[82:])[:,1]
orig=[float(r['prob']) for r in read(folder(55)/'patients.csv') if r['feature']=='composition' and r['cohort']=='time']
print('23-column max diff',np.max(abs(p-orig)))
table(E/'composition.csv',[dict(name=l,train=np.sum(np.array(counts)[:82,i]),time=np.sum(np.array(counts)[82:,i])) for i,l in enumerate(labels)])
assert np.max(abs(p-orig))<1e-6
vals=[r for r in split if r['model']=='bloom' and r['cohort']!='nested' and r['second']=='patch-att' and r['group'] in ['APL','other AML']]
metrics(hehr_apl=vals[2]['effect'],hehr_negative=vals[3]['effect'])
panel('为什么跨库误差降低，漏判却增多？','分组 Brier','',['时间 APL','时间其他','跨库 APL','跨库其他'],[[v,*[round(r[k],4) for r in vals]] for v,k in [('CLS','first_loss'),('图块均值','second_loss')]],'DinoBloom 注意力，按原始诊断分组。固定原头，不改测试阈值。两项分组误差按真实人数加权即可还原总体。','support')
