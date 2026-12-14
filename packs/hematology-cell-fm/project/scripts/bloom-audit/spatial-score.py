from bloom_audit.spatial import *
from bloom_audit.report import panel
from concurrent.futures import ProcessPoolExecutor
note();t=time.time()
choices=load('space-choices.json')
test=[r for r in load('bm.json') if r['split']=='test']
pred={name:np.load(W/f'shift-{name}.npy',mmap_mode='r') for name in C['models']}
feat={name:{(r['id'],int(r['target']),int(r['shift'])):r for r in read(W/f'shift-{name}.csv')} for name in C['models']}
models=C['models']+['grid']
def edge(m):return m-cv2.erode(m,np.ones((3,3),np.uint8))
def target_info(r):
    M,masks=gt(r)
    orig=edge(M)
    dil=np.zeros_like(M)
    pieces=[];adjacent=0
    for g in masks:
        tol=max(1,round(.04*np.sqrt(cv2.countNonZero(g)/np.pi)))
        e=edge(g)&orig
        if not cv2.countNonZero(e):continue
        xx,yy,w,h=cv2.boundingRect(g)
        roi=np.s_[max(yy-tol-2,0):yy+h+tol+2,max(xx-tol-2,0):xx+w+tol+2]
        hit=cv2.distanceTransform(1-e[roi],cv2.DIST_L2,5)<=tol
        dil[roi]|=hit.astype('uint8')
        adjacent|=int(((M[roi]-g[roi]>0)&hit).any())
        pieces.append((e[roi],roi,tol))
    return M,dil,pieces,adjacent
def score(prob,r,threshold,target):
    M,dil,pieces,_=target
    p=(cv2.resize(prob,(r['w'],r['h']),interpolation=cv2.INTER_LINEAR)>=threshold).astype('uint8')
    dice=2*cv2.countNonZero(p&M)/(cv2.countNonZero(p)+cv2.countNonZero(M))
    q=edge(p)
    prec=cv2.countNonZero(q&dil)/max(1,cv2.countNonZero(q))
    hit=0;total=0
    for e,roi,tol in pieces:
        dist=cv2.distanceTransform(1-q[roi],cv2.DIST_L2,5)
        hit+=((dist<=tol)&(e>0)).sum()
        total+=cv2.countNonZero(e)
    rec=hit/max(total,1)
    return dice,2*rec*prec/max(prec+rec,1e-12)
def run(i):
    r=test[i];obs=objects(r);results=[];instances=[]
    full=len(obs)==len(r['gt']) and len(obs)>0
    target=target_info(r) if full else None
    mask0,_=supervision(r)
    a,b,w,h=r['geom']
    for l,d in enumerate(C['shift']):
        for name in models:
            if name=='grid':
                mc=np.zeros((64,64),np.float32)
                for j,x,y,s in obs:mc[int((y*h/r['h']+b)//14),int((x*w/r['w']+a+d)//14)]=1
                mm=coarse(move(mask0,d))
                tc=tm=.5
            else:
                mc,mm=pred[name][i,l].transpose(2,0,1)
                tc=choices[name]['center']['threshold'];tm=choices[name]['mask']['threshold']
            scores=peaks(r,mc,d,tc)
            matched={j for s,j in match(r,scores) if j!=-1}
            prob=restore(mm,r,d)
            meta=dict(model=name,id=r['id'],person=r['group'],shift=d,distance=abs(d))
            result=dict(**meta,targets=len(obs),excluded=len(r['gt'])-len(obs),hits=len(matched),extra=len(scores)-len(matched))
            if full:
                result['dice'],result['bf1']=score(prob,r,tm,target)
                result['adjacent']=target[-1]
            if not r['gt']:result['empty']=float((prob[:,21:-21]>=tm).mean())
            results.append(result)
            for j,x,y,s in obs:
                q=feat.get(name,{}).get((r['id'],j,d),{})
                instances.append(dict(**meta,target=j,cat=r['gt'][j]['cat'],short_side=4*s,hit=int(j in matched),cos=float(q.get('cos','nan')),norm=float(q.get('prenorm','nan'))))
    return results,instances
allrows=[];ins=[]
with ProcessPoolExecutor(12) as pool:
    for i,(a,b) in enumerate(pool.map(run,range(len(test)),chunksize=3)):
        allrows.extend(a);ins.extend(b)
        if i%100==0:print(i,round(time.time()-t,1))
table(E/'fields.csv',allrows);table(E/'objects.csv',ins)
save(W/'space-fields.json',allrows)
# Ratio of sums for detection, macro over positive fields for overlap. Resample patients as clusters.
def totals(data,num,den):
    out=defaultdict(lambda:np.zeros((4,2)))
    for r in data:
        if num not in r:continue
        out[r['person']][r['distance']//7]+=np.array([r[num],r[den] if den else 1])/(1 if r['distance']==0 else 2)
    return np.stack(list(out.values())) if out else None
sums=[];diff=[];slices=[]
for name in models:
    fields=[r for r in allrows if r['model']==name]
    ob=[r for r in ins if r['model']==name]
    for d in [0,7,14,21]:
        sub=[r for r in ob if r['distance']==d]
        median=np.median([r['short_side'] for r in sub])
        for k,part in [('all',sub),('small',[r for r in sub if r['short_side']<=median]),('large',[r for r in sub if r['short_side']>median]),('normal7',[r for r in sub if r['cat']==7]),('abnormal8',[r for r in sub if r['cat']==8])]:
            if not part:continue
            slices.append(dict(model=name,shift=d,slice=k,n=len(part)//(1 if d==0 else 2),patients=len({r['person'] for r in part}),miss=1-np.mean([r['hit'] for r in part]),cos=np.mean([r['cos'] for r in part]),norm=np.mean([r['norm'] for r in part])))
        for q in (0,1):
            part=[r for r in fields if r['distance']==d and r.get('adjacent')==q]
            if part:slices.append(dict(model=name,shift=d,slice=['isolated','contact'][q],n=len(part)//(1 if d==0 else 2),patients=len({r['person'] for r in part}),dice=np.mean([r['dice'] for r in part]),bf1=np.mean([r['bf1'] for r in part])))
    for key0,num,den in [('miss','hits','targets'),('extra','extra',None),('dice','dice',None),('bf1','bf1',None),('empty','empty',None)]:
        m=totals(fields,num,den)
        m=m[m[:,0,1]>0]
        rng=np.random.default_rng(seed)
        draw=rng.integers(len(m),size=(10000,len(m)))
        def rate(z):
            a=z[...,0]/z[...,1]
            return 1-a if key0=='miss' else a
        val=rate(m.sum(0))
        sim=rate(m[draw].sum(1))
        for j,v in enumerate(val):
            lo,hi=np.quantile(sim[:,j],[.025,.975])
            sums.append(dict(model=name,measure=key0,shift=j*7,score=v,lo=lo,hi=hi,den=m[:,0,1].sum(),patients=len(m)))
        for j,k in [(1,0),(2,0),(3,0),(1,2),(3,2)]:
            lo,hi=np.quantile(sim[:,j]-sim[:,k],[.025,.975])
            diff.append(dict(model=name,measure=key0,first=j*7,second=k*7,delta=val[j]-val[k],lo=lo,hi=hi))
        print(name,key0,val,len(m),m[:,0,1].sum())
table(E/'scores.csv',sums);table(E/'paired.csv',diff);table(E/'slices.csv',slices)
save(W/'space-results.json',sums)
metrics(**{r['measure']+str(r['shift']):r['score'] for r in sums if r['model']=='bloom' and r['measure'] in ['miss','dice'] and r['shift'] in [7,14]})
panel('同一幅骨髓图移动半格后，哪些信息改变？','比例','%',['不移','7 像素','14 像素','21 像素'],[[v+' '+lab,*[round(r['score']*100,2) for r in sums if r['model']==model and r['measure']==k]] for model,v in zip(models,['Bloom','DINOv2','真值栅格']) for k,lab in [('miss','漏检率'),('dice','前景 Dice'),('bf1','边界 F1')]],'共同视野左右平均，按患者重抽。只测线性读出。真值栅格走同样的下采样和逆移。')
