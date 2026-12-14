"""Check interior keypoints on candidate pairs, keep release folds and draw nested patients."""
from dense_transfer.geometry import *
from collections import Counter,defaultdict
import concurrent.futures as cf
trace()
rs=read(ROOT/'manifest.json')
x=np.load(ROOT/'f448.npy',mmap_mode='r')
near=read(ROOT/'near.json')
def sift(i):
    a=cv2.cvtColor(x[i],cv2.COLOR_RGB2GRAY)
    l,t,w,h=rs[i]['448']
    mask=np.zeros_like(a);mask[t+6:t+h-6,l+6:l+w-6]=255
    mask[a<32]=0
    mask=cv2.erode(mask,np.ones((11,11),np.uint8))
    kp,d=cv2.SIFT_create(200).detectAndCompute(a,mask)
    return np.float32([v.pt for v in kp]),d
def match(p):
    i,j=p
    a,m=features[i];b,n=features[j]
    if min(len(a),len(b))<8:return
    pairs=cv2.BFMatcher().knnMatch(m,n,k=2)
    ij=[(x.queryIdx,x.trainIdx) for x,y in pairs if x.distance<.72*y.distance]
    if len(ij)<8:return
    u,v=np.int32(ij).T
    mat,ok=cv2.estimateAffinePartial2D(a[u],b[v],method=cv2.RANSAC,ransacReprojThreshold=2.5)
    if mat is None:return
    pts=a[u][ok[:,0]>0]
    if len(pts)>=8 and np.ptp(pts,axis=0).max()>=40:
        return dict(i=i,j=j,split1=rs[i]['split'],split2=rs[j]['split'],inliers=len(pts),matches=len(ij))
with cf.ThreadPoolExecutor(10) as pool:
    features=list(pool.map(sift,range(len(rs))))
    print('interior SIFT',np.percentile([len(k) for k,v in features],[0,1,50]))
    # Out-of-pair search across both data releases, including shifts/rotations.
    cv2.setRNGSeed(17)
    desc=np.concatenate([d[:55] for k,d in features if d is not None])
    ids=np.repeat(np.arange(len(rs)),[min(55,len(k)) for k,d in features])
    matches=cv2.FlannBasedMatcher(dict(algorithm=1,trees=4),dict(checks=48)).knnMatch(desc,desc,k=4)
    hits=Counter()
    for i,m in enumerate(matches):
        other=[a for a in m if ids[a.trainIdx]!=ids[i]]
        if len(other)>1 and other[0].distance<.8*other[1].distance:
            hits[tuple(sorted((int(ids[i]),int(ids[other[0].trainIdx]))))]+=1
    pp=sorted(set(map(tuple,near))|{p for p,v in hits.items() if v>=4})
    print('candidates',len(pp))
    overlaps=[r for r in pool.map(match,pp) if r]
print('geometric overlap',len(overlaps),overlaps[:12])
table(OUT/'overlaps.csv',overlaps)
exclude=set()
for pair in overlaps:
    i,j=pair['i'],pair['j']
    if rs[i]['split']==rs[j]['split'] and rs[i]['group']==rs[j]['group']:exclude.add(j)
    else:exclude.update([i,j])
for r in rs:r['use']=r['idx'] not in exclude
summary=[]
for part in ['pt','pv','pq','bt','bv','bq']:
    rr=[r for r in rs if r['split']==part and r['use']]
    gs=[g for r in rr for g in r['gt']]
    cs=[g['alignment'] for g in gs if 'alignment' in g]
    row=dict(split=part,fields=len(rr),groups=len(set(r['group'] for r in rr)),positive=sum(bool(r['gt']) for r in rr),boxes=len(gs),cells=sum('cell' in g for g in gs),unresolved=sum(len(r.get('unresolved',[])) for r in rr),excluded_from_det=sum(not r['det_ok'] for r in rr),min_r=min(cs) if cs else None)
    print(row);summary.append(row)
table(OUT/'partitions.csv',summary)
support=[]
for kind in ['positive','random']:
    groups=defaultdict(list)
    for r in rs:
        if r['use'] and r['det_ok'] and r['split'] in ('bt','bv') and (kind=='random' or r['gt']):groups[r['group']].append(r)
    print(kind,len(groups))
    for seed in C['support_seeds']:
        rng=np.random.default_rng(seed)
        for k,pid in enumerate(rng.choice(sorted(groups),10,replace=False)):
            r=groups[pid][rng.integers(len(groups[pid]))]
            c=int(rng.choice([g['cell'] for g in r['gt']])) if r['gt'] else None
            support.append(dict(kind=kind,seed=seed,position=k+1,group=pid,idx=r['idx'],boxes=len(r['gt']),cell=c))
assert not {s['group'] for s in support}&{r['group'] for r in rs if r['split']=='bq'}
table(OUT/'support.csv',support)
save(ROOT/'support.json',support);save(ROOT/'locked.json',rs)
metrics(overlaps=len(overlaps),quarantined=len(exclude),cells=sum(r['cells'] for r in summary))
