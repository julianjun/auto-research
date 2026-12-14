"""Post hoc comparison of per-object transitions, keeping both horizontal directions together."""
from bloom_audit.spatial import *
from bloom_audit.report import panel
from PIL import ImageDraw,ImageFont
from bloom_audit.blind import deliver
from bloom_audit.morph import *
note()
def exp(i):return next(Path('experiments').glob(f'EXP-{i:03d}-*'))
objects0=read(exp(80)/'objects.csv')
out=[];paired=[];meta=[];values={}
for name in ['bloom','dino','grid']:
    gt0={(r['id'],int(r['target'])):r for r in objects0 if r['model']==name and r['shift']=='0'}
    ids=sorted(gt0)
    people=np.array([gt0[i]['person'] for i in ids])
    groups,index=np.unique(people,return_inverse=True)
    n=len(groups)
    rng=np.random.default_rng(seed)
    draws=rng.integers(n,size=(10000,n))
    def ci(v):
        num=np.bincount(index,weights=v);den=np.bincount(index)
        return np.quantile(num[draws].sum(1)/den[draws].sum(1),[.025,.975])
    rates={}
    for d in [7,14,21]:
        events=[];drops=[];rescues=[]
        for side in [1,-1]:
            shifted={(r['id'],int(r['target'])):r for r in objects0 if r['model']==name and int(r['shift'])==d*side}
            orig=np.array([int(gt0[i]['hit']) for i in ids])
            change=np.array([int(shifted[i]['hit']) for i in ids])
            cs=np.array([float(shifted[i]['cos']) for i in ids])
            norm=np.array([float(shifted[i]['norm'])-float(gt0[i]['norm']) for i in ids])
            events.append((orig!=change).astype(float));drops.append((orig>change).sum());rescues.append((orig<change).sum())
            for i,t in enumerate(ids):
                meta.append(dict(model=name,shift=d*side,id=t[0],target=t[1],person=people[i],old=orig[i],new=change[i],changed=events[-1][i],cos=cs[i],norm_delta=norm[i]))
        v=rates[d]=np.mean(events,axis=0);lo,hi=ci(v)
        out.append(dict(model=name,shift=d,n=len(v),patients=n,net=(sum(drops)-sum(rescues))/(2*len(v)),flips=v.mean(),lost_right=drops[0],added_right=rescues[0],lost_left=drops[1],added_left=rescues[1],lo=lo,hi=hi))
        print(name,d,drops,rescues,v.mean())
    for d in (7,21):
        v=rates[d]-rates[14];lo,hi=ci(v)
        paired.append(dict(model=name,first=d,second=14,delta=v.mean(),lo=lo,hi=hi))
        if name!='grid':values[f'{name}_{d}']=v.mean()
table(E/'transitions.csv',out);table(E/'contrasts.csv',paired);table(E/'individual.csv',meta)
features=[]
for name in C['models']:
    for d in (7,14,21):
        for flag in (0,1):
            rr=[r for r in meta if r['model']==name and abs(r['shift'])==d and r['changed']==flag]
            features.append(dict(model=name,distance=d,changed=flag,n_directions=len(rr),cos=np.mean([v['cos'] for v in rr]),abs_norm=np.mean([abs(v['norm_delta']) for v in rr])))
table(E/'tokens.csv',features)
# Blind sample one example per outcome per audit. Screen raw and modified versions at the same magnification.
cases=[];counts=[];used=set()
order=['10','01','11','00']
rows=load('cell.json')
wbc={r['id']:r for r in rows if r['split']=='test'}
info={r['id']:r for r in load('morph.json')}
data=release();axes=load('axes.json')
for idx,task,edit in [(73,'size','large'),(74,'Monocyte-color','cyto-purple')]:
    candidates=[r for r in read(exp(idx)/'cases.csv') if r['task']==task and r['model']=='bloom' and r['readout']=='cls' and r['edit']==edit]
    for tag in order:
        group=[r for r in candidates if r['ok']+r['edited_ok']==tag]
        counts.append(dict(kind=task,transition=tag,n=len(group),total=len(candidates)))
        group.sort(key=lambda r:(wbc[r['id']]['label']!='Eosinophil',abs(float(r['clean_true'])-.5),key(r['id'])))
        s=next(r for r in group if r['id'] not in used)
        u=s['id'];used.add(u)
        x,y=pair(data,wbc[u])
        img=scale_set(x,y,info[u])[edit] if idx==73 else local_set(x,y,info[u],axes)[0][edit]
        cases.append((x,img,dict(id=u,kind=task,op=edit,tag=tag,original=s['clean_pos'],modified=s['change_pos'])))
bm={r['id']:r for r in load('bm.json') if r['split']=='test'}
z=archive();cand=[r for r in meta if r['model']=='bloom' and r['shift']==7]
sel=load('space-choices.json')['bloom'];pr=np.load(W/'shift-bloom.npy',mmap_mode='r')
sheet=Image.new('RGB',(4*224,4*258+44),'white');pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc',15,index=2)
pen.text((5,4),'同一颗目标 · 对齐回原位置，青色为真值，橙色为前景预测，黄点为中心峰',font=font,fill='#213647')
for z0,tag in enumerate(order):
    q=[r for r in cand if str(r['old'])+str(r['new'])==tag]
    counts.append(dict(kind='spatial',transition=tag,n=len(q),total=len(cand)))
    q.sort(key=lambda r:(bm[r['id']]['gt'][r['target']]['cat']!=7,key(r['id'])))
    s=next(r for r in q if r['person'] not in used)
    used.add(s['person'])
    r=bm[s['id']];j=s['target']
    raw0,_=rawbm(z,r)
    a,b,w,h=r['geom']
    x,y,u,v=r['gt'][j]['box'];x=int((x+u/2)*w/r['w']+a);y=int((y+v/2)*h/r['h']+b)
    def roi(im,radius=108):
        img=cv2.copyMakeBorder(im,radius,radius,radius,radius,cv2.BORDER_REPLICATE)
        return img[y:y+radius*2,x:x+radius*2]
    cases.append((roi(raw0),roi(move(raw0,7)),dict(id=r['id'],kind='center',op='right7',tag=tag,target=j)))
    mask0,_=supervision(r)
    for k,d in enumerate([0,7,14,21]):
        l=C['shift'].index(d)
        m=pr[list(bm).index(r['id']),l]
        pm=restore(m[:,:,1],r,d)
        predmask=np.zeros_like(mask0,dtype='uint8');predmask[b:b+h,a:a+w]=pm>=sel['mask']['threshold']
        x0=raw0.copy()
        for mask,color0 in [((mask0>=.5).astype('uint8'),(0,255,219)),(predmask,(255,118,39))]:
            cv2.drawContours(x0,cv2.findContours(mask,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)[0],-1,color0,1)
        for prob,u0,v0 in peaks(r,m[:,:,0],d,sel['center']['threshold']):cv2.circle(x0,(round(u0*w/r['w']+a),round(v0*h/r['h']+b)),3,(255,255,0),-1)
        label=['检出→漏掉','漏掉→检出','两次检出','两次漏掉'][z0]
        pen.text((k*224+4,z0*258+41),label+'　+'+str(d)+' 像素',font=font,fill='#213647')
        sheet.paste(Image.fromarray(roi(x0)),(k*224,z0*258+68))
sheet.save(E/'transition.png')
deliver('B',cases)
table(E/'sample-counts.csv',counts)
metrics(**values)
panel('总漏检率相近，还是原来那些细胞吗？','检出状态改变','%',['移动 7','移动 14','移动 21'],[[title,*[round(r['flips']*100,2) for r in out if r['model']==name]] for name,title in [('bloom','DinoBloom'),('dino','DINOv2'),('grid','真值栅格')]],'看结果后追加的同对象统计。153 个目标，左右平均，36 位患者整组重抽。没有改变阈值。','main')
