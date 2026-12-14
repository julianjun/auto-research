from bloom_audit.cells import *
from bloom_audit.report import panel,interval
from transfer.heads import apply
from scipy.special import expit,softmax
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import roc_auc_score
from scipy.optimize import linear_sum_assignment
note()
rows=load('cell.json');info={r['id']:r for r in load('morph.json')};ed=load('edits.json')
mode=sys.argv[1]
classes=np.array([r['label'] for r in rows])
types=np.array([r['split'] for r in rows])
def resample(delta):
    delta=np.asarray(delta)
    ix=np.random.default_rng(seed).integers(len(delta),size=(10000,len(delta)))
    return interval(delta,ix)
def natural():
    ids=[i for i,r in enumerate(rows) if r['split']!='ku' and info[r['id']].get('n',0)>=2]
    g=[info[rows[i]['id']] for i in ids]
    tr=types[ids]=='train';te=types[ids]=='test';y=np.array([r['size']=='big' for r in g])
    vals=classes[ids];onehot=(vals[:,None]==cl)
    cov=np.array([[r['radius'],np.log1p(r['focus']),r['offset']] for r in g])
    out=[];pred={}
    for field in ('diam','ratio'):
        x=np.column_stack([onehot,cov,[r[field] for r in g]])
        z=StandardScaler().fit(x[tr]).transform(x)
        model=LogisticRegression(C=1,class_weight='balanced',max_iter=3000).fit(z[tr],y[tr])
        p=pred[field]=model.predict_proba(z)[:,1]
        for l in ['all']+cl:
            u=te if l=='all' else (te&(vals==l))
            out.append(dict(feature=field,group=l,n=u.sum(),positive=y[u].sum(),auc=roc_auc_score(y[u],p[u]) if len(set(y[u]))>1 else '',brier=np.mean((p[u]-y[u])**2)))
    table(E/'natural.csv',out)
    # Within type, pair smaller and larger observed RBC diameter at matched target size, radius, and focus.
    matches=[]
    for l in cl:
        ix=np.flatnonzero(te&(vals==l))
        red=np.array([g[i]['red'] for i in ix]);lo=ix[red<np.median(red)];hi=ix[red>=np.median(red)]
        covs=np.column_stack([cov[:,:2],[r['diam'] for r in g]])
        z=StandardScaler().fit(covs[tr]).transform(covs)
        distance=abs(z[lo,None]-z[None,hi])
        mat=np.linalg.norm(distance,axis=-1);mat[distance.max(-1)>.4]=1e6
        a,b=linear_sum_assignment(mat)
        for i,j in zip(a,b):
            if mat[i,j]>=1e6:continue
            u,v=lo[i],hi[j]
            matches.append(dict(label=l,first=g[u]['id'],second=g[v]['id'],diff_red=g[v]['red']-g[u]['red'],diff_diam=g[v]['diam']-g[u]['diam'],diff_big=int(y[v])-int(y[u]),distance=mat[i,j]))
    table(E/'matched.csv',matches)
    st=resample(((pred['ratio']-y)**2-(pred['diam']-y)**2)[te])
    save(E/'natural-summary.json',dict(matched=resample([t['diff_big'] for t in matches]),predictive=st))
    print('natural',out[0],out[6],st,'matched',len(matches))
if mode=='scale':natural()
by=defaultdict(dict)
for k,r in enumerate(ed):
    if (mode=='scale')==(r['kind']=='scale'):by[r['kind'],r['edit']][r['i']]=k
pairs=[];detail=[];changes=[];summary={}
for model in C['models']:
    raw=np.load(W/f'cell-{model}.npz')['feat'][:,0]
    edited=np.load(W/f'edit-{model}.npy')
    def score(x,task,idx,j):
        w=np.load(W/f'{model}-0-{task}-{["cls","patch"][j]}.npz')
        t=apply(w,x[:,j]);names=w['names'].tolist()
        field={'size':'cell_size','nucleus':'nucleus_shape','five':'label'}.get(task,'cytoplasm_colour')
        y=np.array([names.index(rows[i][field]) for i in idx])
        if t.shape[1]==1:
            p=expit(t);p=np.hstack([1-p,p])
        else:p=softmax(t,axis=1)
        return p[np.arange(len(p)),y],p[:,1],(p.argmax(1)==y).astype(float)
    comparisons=([('scale','large','small'),('scale','blank_large','blank_small')] if mode=='scale' else [('local',reg+'-purple',reg+'-blue') for reg in ('cyto','red','blank')]+[('local',reg+'-'+v,'zero') for reg in ('cyto','red','blank') for v in ('light','orth')]+[('stain','p','m'),('stain','pp','mm')])
    for kind,k1,k2 in comparisons:
        a=by[kind,k1];b=by[kind,k2]
        for label in (['all']+cl if mode=='scale' else ['Monocyte','Lymphocyte']):
            keep=[i for i in a if (k2=='zero' or i in b) and (label=='all' or classes[i]==label) and (mode=='scale' or rows[i]['cytoplasm_colour'] in ['blue','purple blue'])]
            if not keep:continue
            x=edited[[a[i] for i in keep]];y=raw[keep] if k2=='zero' else edited[[b[i] for i in keep]]
            for task in (['size','five','nucleus'] if mode=='scale' else [label+'-color','five','nucleus']):
                for j,variant in enumerate(['cls','patch']):
                    tx,px,ux=score(x,task,keep,j);ty,py,uy=score(y,task,keep,j);t0,p0,u0=score(raw[keep],task,keep,j)
                    delta=px-py if task=='size' or task.endswith('-color') else tx-ty
                    meta=dict(model=model,readout=variant,label=label,task=task,kind=kind,first=k1,second=k2)
                    pairs.append(dict(**meta,**resample(delta),abs_change=abs(delta).mean(),true_delta=(tx-ty).mean(),first_vs_clean=(tx-t0).mean(),second_vs_clean=(ty-t0).mean(),first_flips=(ux!=u0).sum(),second_flips=(uy!=u0).sum()))
                    if label=='all' or mode!='scale':
                        for edit,tt,pp,uu in [(k1,tx,px,ux),(k2,ty,py,uy)]:
                            if edit=='zero':continue
                            for l,i in enumerate(keep):
                                detail.append(dict(**meta,edit=edit,id=rows[i]['id'],clean_true=t0[l],change_true=tt[l],clean_pos=p0[l],change_pos=pp[l],ok=int(u0[l]),edited_ok=int(uu[l])))
                    if (task=='size' and label=='all' or task.endswith('-color')) and j==0:print(model,k1,label,len(keep),delta.mean())
table(E/'changes.csv',pairs);table(E/'cases.csv',detail)
def get(model,first,label,task,rd):
    return next(r for r in pairs if r['model']==model and r['first']==first and r['label']==label and r['task']==task and r['readout']==rd)
if mode=='scale':
    for model in C['models']:
        for key in ['large','blank_large']:summary[model+'_'+key]=get(model,key,'all','size','cls')['effect']
    panel('红细胞变大时，白细胞更少被判大吗？','大尺寸概率变化','百分点',['Bloom CLS','Bloom 图块','DINOv2 CLS','DINOv2 图块'],[[lab,*[round(get(m,k,'all','size',v)['effect']*100,3) for m in C['models'] for v in ['cls','patch']]] for k,lab in [('large','放大减缩小'),('blank_large','等面积空白操作')]],'仅改变可分离的邻近红细胞，遮挡与触边者排除。只检验操作敏感性，仍需人工检查。')
else:
    for label in ['Monocyte','Lymphocyte']:
        for k in ['cyto','red']:summary[label+'_'+k]=get('bloom',k+'-purple',label,label+'-color','cls')['effect']
    panel('哪个区域的颜色最能改变胞质色判断？','紫蓝色概率变化','百分点',['单核 CLS','单核图块','淋巴 CLS','淋巴图块'],[[lab,*[round(get('bloom',reg+'-purple',label,label+'-color',v)['effect']*100,3) for label in ['Monocyte','Lymphocyte'] for v in ['cls','patch']]] for reg,lab in [('cyto','胞质'),('red','红细胞'),('blank','空白')]],'在匹配区域沿训练组颜色差轴改变正负方向，仅为模型敏感性，不代表真实重染。')
metrics(**summary)
