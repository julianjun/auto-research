from bloom_audit.spatial import *
from bloom_audit.report import panel
note();rows=load('bm.json');summary=[];picked={}
for name in C['models']:
    f=np.load(W/f'converged-{name}.npz')
    scores=f['pred'];dev=f['dev']
    candidates=np.arange(1,100)/100
    curves=np.zeros((4,99));patient_count=0
    rec=[[] for _ in range(4)];n=0
    for i,k in enumerate(dev):
        r=rows[k]
        obs=objects(r);n+=len(obs)
        for j in range(4):rec[j].extend(match(r,peaks(r,scores[i,:,:,j],0,.001)))
        if obs and len(obs)==len(r['gt']):
            patient_count+=1
            mask=gt(r)[0]
            a,b,w,h=r['geom'];mask=cv2.resize(mask,(w,h),interpolation=cv2.INTER_NEAREST)>0
            for j in range(4):
                p=restore(scores[i,:,:,j+4],r,0)
                binid=np.minimum((p*100).astype(int),100)
                area=np.bincount(binid.ravel(),minlength=101)[::-1].cumsum()[::-1][1:100]
                tp=np.bincount(binid[mask],minlength=101)[::-1].cumsum()[::-1][1:100]
                curves[j]+=2*tp/(area+mask.sum())
    picked[name]={}
    for j in range(4):
        q=np.array(rec[j])
        scores0,ii=np.unique(q[:,0],return_inverse=True)
        tp=np.bincount(ii,weights=q[:,1]>=0)[::-1].cumsum()[::-1]
        f1=2*tp/(n+np.bincount(ii)[::-1].cumsum()[::-1])
        z=f1.argmax();w=curves[j].argmax()
        for task,t,score in [('center',scores0[z],f1[z]),('mask',candidates[w],curves[j,w]/patient_count)]:
            row=dict(model=name,task=task,c=C['C'][j],idx=j+4*(task=='mask'),threshold=t,score=score,n=n if task=='center' else patient_count)
            summary.append(row)
            if task not in picked[name] or score>picked[name][task]['score']:picked[name][task]=row
    print(name,picked[name])
save(W/'space-choices.json',picked)
table(E/'dev.csv',summary)
metrics(**{n+'_'+t:r['score'] for n,values in picked.items() for t,r in values.items()})
panel('开发组确定中心和轮廓工作点','开发分数','%',['中心 F1','含目标视野 Dice'],[[n,*[round(100*v[k]['score'],2) for k in ['center','mask']]] for n,v in picked.items()],'只用第一折训练内独立开发患者。中心以真值短边四分之一为容差，轮廓在含目标视野。','support')
