from bloom_audit.cells import *
from bloom_audit.report import panel
from transfer.heads import fit,apply
from sklearn.metrics import balanced_accuracy_score,f1_score,confusion_matrix
from scipy.special import softmax,expit
from concurrent.futures import ProcessPoolExecutor
note()
rows=load('cell.json');n=len(rows)
def col(t):return np.array([r.get(t,'') for r in rows])
source=col('split')=='train';valid=col('split')=='val';test=col('split')=='test';ku=col('split')=='ku'
label=col('label');ids=col('id')
def descriptor(k,field,keep,names):return dict(key=k,field=field,keep=keep,names=names)
tasks=[descriptor('five','label',np.ones(n,bool),cl),descriptor('size','cell_size',~ku,['small','big']),descriptor('nucleus','nucleus_shape',~ku,sorted(set(col('nucleus_shape')[source]))),descriptor('granule','granule_colour',~ku,sorted(set(col('granule_colour')[source])))]
for c in ['Monocyte','Lymphocyte']:
    mask=label==c
    for k,field,names in [('color','cytoplasm_colour',['blue','purple blue']),('shape','nucleus_shape',[a for a,_ in Counter(col('nucleus_shape')[source&mask]).most_common(2)])]:
        tasks.append(descriptor(c+'-'+k,field,(~ku)&mask&np.isin(col(field),names),names))
def bootstrap(a,b,y,group,k,measure):
    # Resample either independent source representatives or complete KU patients.
    _,g=np.unique(group,return_inverse=True)
    count=g.max()+1
    def cm(p):
        return np.bincount(g*k*k+y*k+p,minlength=count*k*k).reshape(count,k*k)
    mat=np.hstack([cm(a),cm(b)])
    def value(q):
        c=q.reshape(-1,k,k).astype(float)
        true=c.sum(2);pred=c.sum(1);diag=np.diagonal(c,axis1=1,axis2=2)
        if measure=='bacc':return (diag/true.clip(min=1)).mean(1)
        return (2*diag/(true+pred).clip(min=1)).mean(1)
    rng=np.random.default_rng(seed)
    pieces=[]
    for i in range(0,C['bootstrap'],200):
        take=rng.integers(count,size=(200,count))
        cm0=np.stack([np.bincount(t,minlength=count) for t in take])@mat
        pieces.append(value(cm0[:,:k*k])-value(cm0[:,k*k:]))
    return np.quantile(np.hstack(pieces),[.025,.975])
def run(args):
    name,l,t=args
    X=db[name][:,l]
    key0,names=t['key'],t['names']
    target=col(t['field'])
    y=np.array([names.index(u) if u in names else -1 for u in target])
    train=source&t['keep'];dev=valid&t['keep']
    ref={u:Counter(y[train&(label==u)]).most_common(1)[0][0] for u in sorted(set(label[train]))}
    pred=[];rec=[];pairs=[];pr=[];params=[]
    for j,variant in enumerate(['cls','patch']):
        head,par=fit(X[:,j],y,train,dev)
        params.append(par)
        np.savez(W/f'{name}-{l}-{key0}-{variant}.npz',**head,names=names)
        z=apply(head,X[:,j])
        prob=softmax(z,axis=1) if z.shape[1]>1 else np.hstack([1-expit(z),expit(z)])
        pr.append(prob)
    for split,mask in [('test',test),('ku',ku)]:
        mask=mask&t['keep']
        if not mask.any():continue
        ix=np.flatnonzero(mask);yy=y[mask]
        assert yy.min()>=0
        meta=dict(model=name,layer=[12,6][l],task=key0,split=split,n=len(ix),ntrain=int(train.sum()),ndev=int(dev.sum()),classes='|'.join(names),counts='|'.join(map(str,np.bincount(yy))))
        q=[prob[mask].argmax(1) for prob in pr]
        if key0!='five':q.append(np.array([ref[t0] for t0 in label[mask]]))
        for idx,(var,p) in enumerate(zip(['cls','patch','label_only'],q)):
            cm=confusion_matrix(yy,p,labels=np.arange(len(names)))
            rec.append(dict(**meta,readout=var,**(params[idx] if idx<2 else {}),macro=f1_score(yy,p,average='macro',zero_division=0),balanced=balanced_accuracy_score(yy,p),matrix=json.dumps(cm.tolist()),recall=json.dumps((cm.diagonal()/cm.sum(1).clip(min=1)).tolist())))
        measure='macro' if key0 in ['five','granule'] else 'balanced'
        group=col('person')[mask] if split=='ku' else ids[mask]
        lo,hi=bootstrap(*q[:2],yy,group,len(names),'bacc' if measure=='balanced' else 'macro')
        pairs.append(dict(**meta,measure=measure,delta=rec[-len(q)][measure]-rec[1-len(q)][measure],lo=lo,hi=hi,units=len(set(group))))
        for i in ix:
            pred.append(dict(model=name,layer=meta['layer'],task=key0,split=split,id=ids[i],group=rows[i].get('person',ids[i]),truth=names[y[i]],cls=names[pr[0][i].argmax()],patch=names[pr[1][i].argmax()],score_cls=pr[0][i,y[i]],score_patch=pr[1][i,y[i]]))
    return rec,pairs,pred
db={}
for name in C['models']:
    f=np.load(W/f'cell-{name}.npz')
    assert f['manifest']==sha(W/'cell.json')
    db[name]=f['feat']
out=[];changes=[];people=[]
with ProcessPoolExecutor(8) as pool:
    for a,b,c in pool.map(run,[(name,l,t) for name in C['models'] for l in [0,1] for t in tasks]):
        out.extend(a);changes.extend(b);people.extend(c)
table(E/'readouts.csv',out);table(E/'patients.csv',people);table(E/'paired.csv',changes)
save(W/'cell-results.json',out)
main=[t for t in out if t['layer']==12 and t['readout']!='label_only']
metrics(**{r['model']+'_'+r['readout']:r['macro'] for r in main if r['split']=='ku'})
panel('同类内的胞质颜色和核形还读得出来吗？','平衡准确率','%',['Bloom CLS','Bloom 图块','DINOv2 CLS','DINOv2 图块','只知类别'],[[lab,*[round(r['balanced']*100,2) for r in main if r['task']==k],50] for k,lab in [('Monocyte-color','单核胞质色'),('Lymphocyte-color','淋巴胞质色'),('Monocyte-shape','单核核形'),('Lymphocyte-shape','淋巴核形')]],'各自二分类。胞质比较蓝与紫蓝，核形取训练中最多的两类。五分类 KU 宏 F1 另列，不能推断属性造成了分类错误。')
