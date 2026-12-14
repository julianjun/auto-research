"""Observe where a previously counted target stopped qualifying, without changing the threshold."""
from bloom_audit.spatial import *
from bloom_audit.report import panel
note()
rows=[r for r in load('bm.json') if r['split']=='test']
heads=load('space-choices.json')
prior=read(next(Path('experiments').glob('EXP-080-*/objects.csv')))
truth={(r['model'],r['id'],int(r['target']),int(r['shift'])):int(r['hit']) for r in prior}
dense=[]
for name in C['models']:
    scores=np.load(W/f'shift-{name}.npy',mmap_mode='r')
    t=heads[name]['center']['threshold']
    for i,r in enumerate(rows):
        if not objects(r):continue
        x0,y0,w,h=r['geom']
        for l,d in enumerate(C['shift']):
            p=scores[i,l,:,:,0]
            local=p==cv2.dilate(p,np.ones((3,3),np.uint8))
            y,x=np.indices(p.shape)
            u=(x*14+7-d-x0);v=(y*14+7-y0)
            inside=(u>=21)&(u<w-21)&(v>=0)&(v<h)
            hits={j for _,j in match(r,peaks(r,p,d,t)) if j!=-1}
            for j,cx,cy,tol in objects(r):
                hit=j in hits
                assert hit==truth[name,r['id'],j,d]
                mask=(np.hypot(u*r['w']/w-cx,v*r['h']/h-cy)<=tol)&inside
                grid=p[mask];peak=p[mask&local]
                gp=grid.max(initial=0);mp=peak.max(initial=0)
                if hit:reason='detected'
                elif not mask.any():reason='no_grid'
                elif gp<t:reason='below'
                elif mp<t:reason='nonpeak'
                else:reason='matched_elsewhere'
                dense.append(dict(model=name,id=r['id'],target=j,patient=r['group'],cat=r['gt'][j]['cat'],diam=4*tol,shift=d,hit=int(hit),reason=reason,threshold=t,cells=len(grid),best=gp,peak=mp))
table(E/'evidence.csv',dense)
lookup={(r['model'],r['id'],r['target'],r['shift']):r for r in dense}
events=[];totals=[];diff=[]
for name in C['models']:
    median=np.median([r['diam'] for r in dense if r['model']==name])
    for d in (7,14,21):
        for stage in ('lost','found'):
            rec=[]
            for r in dense:
                if r['model']!=name or abs(r['shift'])!=d:continue
                ref=lookup[name,r['id'],r['target'],0]
                if r['hit']==ref['hit'] or (r['hit']==1)!=(stage=='found'):continue
                failed=r if stage=='lost' else ref
                rec.append(failed['reason'])
                events.append(dict(model=name,stage=stage,id=r['id'],target=r['target'],shift=r['shift'],cause=failed['reason'],miss_score=failed['best'],hit_score=max(r['peak'],ref['peak'])))
            totals.append(dict(model=name,distance=d,stage=stage,n=len(rec),**{k:rec.count(k) for k in ['no_grid','below','nonpeak','matched_elsewhere']}))
        for slice_name in ['small','large','normal','abnormal']:
            a=[r for r in dense if r['model']==name and abs(r['shift'])==d and {'small':r['diam']<=median,'large':r['diam']>median,'normal':r['cat']==7,'abnormal':r['cat']==8}[slice_name]]
            diff.append(dict(model=name,distance=d,slice=slice_name,n=len(a)//2,patients=len({r['patient'] for r in a}),flips=np.mean([r['hit']!=lookup[name,r['id'],r['target'],0]['hit'] for r in a])))
table(E/'events.csv',events);table(E/'reasons.csv',totals);table(E/'size.csv',diff)
print(totals)
def val(name,d,k):return sum(r[k] for r in totals if r['model']==name and r['distance']==d)
metrics(below=val('bloom',7,'below'),nonpeak=val('bloom',7,'nonpeak'))
panel('状态改变时，未命中的一侧卡在哪里？','方向合计次数','次',['Bloom 7','Bloom 14','Bloom 21','DINOv2 7','DINOv2 14','DINOv2 21'],[[label,*[val(n,d,k) for n in C['models'] for d in (7,14,21)]] for k,label in [('below','容差内均未到阈值'),('nonpeak','过阈值却无合格峰'),('no_grid','无格点'),('matched_elsewhere','峰已匹配别处')]],'左右和得失均计一次，非独立样本。每种原因按失败一侧判定，不等于表征变化的根因。','support')
