from dense_transfer.geometry import *
from collections import Counter
import concurrent.futures as cf
trace()
rs=read(ROOT/'manifest.json')
a=np.load(ROOT/'f448.npy',mmap_mode='r')
near=np.array(read(ROOT/'near.json'))
print('unique hashes',len(set(r['sha256'] for r in rs)))
print('unresolved',[(r['idx'],v[1]) for r in rs for v in r.get('unresolved',[])])
def icon(r):
    x,y,w,h=r['448']
    v=cv2.cvtColor(a[r['idx'],y:y+h,x:x+w],cv2.COLOR_RGB2GRAY)
    center=v[h//4:-h//4,w//4:-w//4]
    q=cv2.resize(v,(128,128),interpolation=cv2.INTER_AREA).astype(np.float32)
    mid=cv2.resize(center,(64,64),interpolation=cv2.INTER_AREA).astype(np.float32)
    return mid.ravel(),(mid-cv2.GaussianBlur(mid,(9,9),2)).ravel(),np.array([v.std(),center.std(),(v<10).mean(),(center<10).mean()])
with cf.ThreadPoolExecutor(10) as ex:mid,edge,stat=map(np.stack,zip(*ex.map(icon,rs)))
for split in ['bt','pt','pq']:
    print(split,np.median(stat[[r['split']==split for r in rs]],axis=0))
def sim(z):
    z-=z.mean(1,keepdims=True)
    z/=np.maximum(np.linalg.norm(z,axis=1,keepdims=True),1e-8)
    return z@z.T
s,t=sim(mid),sim(edge)
print('candidate center/edge correlations',np.percentile(s[tuple(near.T)],[0,50,95,99,100]),np.percentile(t[tuple(near.T)],[0,50,95,99,100]))
ids=np.argwhere(np.triu((s>.75)|(t>.6),1))
print('central matches',len(ids))
pairs=[dict(i=i,j=j,split1=rs[i]['split'],split2=rs[j]['split'],mid=s[i,j],edge=t[i,j]) for i,j in ids]
print(sorted(pairs,key=lambda r:-r['edge'])[:20])
table(OUT/'pairs.csv',pairs)
metrics(central_candidates=len(ids),exact=len(rs)-len(set(r['sha256'] for r in rs)),median_center_r=float(np.median(s[tuple(near.T)])))
