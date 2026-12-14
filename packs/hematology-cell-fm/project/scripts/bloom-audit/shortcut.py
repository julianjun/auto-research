from bloom_audit.mil import *
from bloom_audit.report import *
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from concurrent.futures import ProcessPoolExecutor
note()
m=load('mil.json');rows=m['rows'];pat=m['pat']
bags,y,fold=indices(m)
tr=np.arange(82);te=np.arange(82,106)
kinds=sorted({r['kind'] for r in rows[:len(load('source.json')['rows'])]}|{'unknown','conflict'})
def features(p):
    r=[rows[i] for i in p['idx']]
    q=Counter(i['kind'] for i in r)
    return dict(count=[sum(rows[i]['s'] for i in p['raw'])],unsigned=[int(any(rows[i]['u'] for i in p['raw']))],size=np.mean([i['size'] for i in r],0),color=p['color'],composition=[q[k]/len(r) for k in kinds],promyelo=[q['Promyelocyte']/len(r)])
design=[features(p) for p in pat[:106]]
print('cells',len(kinds),kinds)
save(E/'features.json',dict(kinds=kinds))
out=[];pred=[];summary={}
for var in design[0]:
    x=np.array([r[var] for r in design])
    a=StandardScaler().fit(x[tr]).transform(x)
    model=LogisticRegression(C=1,solver='lbfgs',max_iter=3000).fit(a[tr],y[tr])
    for ixs,c in [(tr,'apparent'),(te,'time')]:
        p=model.predict_proba(a[ixs])[:,1]
        stat,loss,q=summarize(p,y[ixs])
        out.append(dict(model='logistic',cohort=c,feature=var,**stat))
        for i,x0 in zip(ixs,p):pred.append(dict(model='logistic',cohort=c,case=pat[i]['id'],label=y[i],feature=var,prob=x0))
        if c=='time' and var in ['composition','unsigned']:summary[var]=stat['auc']
def groups_by_type(p):
    result=defaultdict(list)
    for i in p['idx']:result[rows[i]['kind']].append(i)
    return result
bycase=[groups_by_type(p) for p in pat[:106]]
def replace(indices,foldid):
    # Donor conditional on morphology, independent of disease. Each donor patient equally likely.
    rng=np.random.default_rng(seed+foldid+2)
    source=defaultdict(list)
    for i in tr[fold[tr]!=foldid]:
        for k,v in bycase[i].items():source[k].append(v)
    out=np.empty((2,len(indices),8,32,32),dtype=np.int32)
    misses=np.zeros(len(indices),int)
    for b,i in enumerate(indices):
        for j,l in np.ndindex((8,32)):
            k=rows[bags[i,j,l]]['kind']
            out[0,b,j,:,l]=rng.choice(bycase[i][k],32)
            pool=source[k]
            if not pool:
                misses[b]+=1
                out[1,b,j,:,l]=0
            else:
                a=rng.integers(len(pool),size=32)
                z=rng.random(32)
                out[1,b,j,:,l]=[pool[t][int(u*len(pool[t]))] for t,u in zip(a,z)]
    return out,misses
@torch.inference_mode()
def transfer(f):
    # For the independent memory control use only source validation donors, unexposed to this trained head.
    x=data['clean']
    source=np.flatnonzero(fold[:82]==f)
    source_groups=defaultdict(list)
    for i in source:
        for k,ix in bycase[i].items():source_groups[k].append(ix)
    rng=np.random.default_rng(seed+f+317)
    alt=np.zeros((24,8,32,32),dtype=np.int32);missing=np.zeros(24,int)
    for b,i in enumerate(te):
        for j,l in np.ndindex((8,32)):
            pool=source_groups[rows[bags[i,j,l]]['kind']]
            if not pool:missing[b]+=1;continue
            a=rng.integers(len(pool),size=32);z=rng.random(32)
            alt[b,j,:,l]=[pool[t][int(u*len(pool[t]))] for t,u in zip(a,z)]
    ids,failed=replace(te,f)
    preds=[]
    for s in C['seed']:
        h=head(name,'cls-att',s,f)
        v,w=h.components(h.select(h.standardize(x[:len_deep])))
        def prob(i):
            return (w[i].softmax(-1)*v[i]).sum(-1).sigmoid().numpy()
        preds.append(np.stack([prob(ids[0]),prob(ids[1]),prob(alt)]))
    return np.stack(preds,1),failed,missing
coverage=[];changes=[]
for name in C['models']:
    _,data=dataset(name,keys=['clean','blur'])
    len_deep=1+max(max(p['raw']) for p in pat[:106])
    raw=np.load(W/f'clean-{name}.npz')
    for c,ix in [('time',te),('hehr',np.arange(106,len(y)))]:
        ref=raw[f'{c}-cls-att-32']
        with torch.inference_mode():
            a=data['blur'][bags[ix]]
            blur=np.stack([np.mean([head(name,'cls-att',s,f).predict(a).numpy() for f in range(5)],0) for s in C['seed']],1)
        changes.append(diff(dict(model=name,cohort=c,against='original',feature='blur'),y[ix],blur,ref))
        for lab,p in [('clean',ref),('blur',blur)]:
            stat,_,q=summarize(p,y[ix],ref)
            out.append(dict(model=name,cohort=c,feature=lab,**stat))
            for i,x0 in zip(ix,q):pred.append(dict(model=name,cohort=c,case=pat[i]['id'],label=y[i],feature=lab,prob=x0))
    with ProcessPoolExecutor(5) as pool:res=list(pool.map(transfer,range(5)))
    stack=np.mean([r[0] for r in res],0)
    for j,lab in enumerate(['same','train_donor','heldout_donor']):
        miss=np.zeros(len(te)) if j==0 else np.sum([r[j] for r in res],0)
        keep=miss==0;u=stack[j,:,keep]
        ref=raw['time-cls-att-32'][keep]
        Y=y[te][keep]
        for i,n in zip(te,miss):coverage.append(dict(model=name,case=pat[i]['id'],feature=lab,missing=int(n),total=5*8*32))
        if len(set(Y))<2:continue
        stat,_,q=summarize(u,Y,ref)
        out.append(dict(model=name,cohort='time',feature=lab,**stat))
        changes.append(diff(dict(model=name,cohort='time',against='original',feature=lab),Y,u,ref))
        if j:changes.append(diff(dict(model=name,cohort='time',against='same',feature=lab),Y,u,stack[0,:,keep]))
        for i,x0 in zip(te[keep],q):pred.append(dict(model=name,cohort='time',case=pat[i]['id'],label=y[i],feature=lab,prob=x0))
    del data
table(E/'references.csv',out);table(E/'replacement.csv',changes);table(E/'patients.csv',pred);table(E/'coverage.csv',coverage)
print(summary)
metrics(**summary)
panel('只看导出与细胞构成能分到什么程度？','AUROC','', ['训练内拟合','时间验证'],[[label,*[round(a['auc'],4) for a in out if a['feature']==k]] for k,label in zip(design[0],['签发图数量','附未签发图','裁图宽高','低纹理色度','形态构成','早幼粒比例'])],'只看 82 人训练内和 24 人时间验证。目录变量未给主模型。构成可以是有效诊断证据。')
