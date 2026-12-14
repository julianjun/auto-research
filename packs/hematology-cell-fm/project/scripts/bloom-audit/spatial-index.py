from bloom_audit.spatial import *
from concurrent.futures import ThreadPoolExecutor
note()
z=archive();rows=read_bm(z)
def prepare(r):
    x,g=rawbm(z,r)
    r['geom']=g
    r['digest']=hashlib.sha256(x).hexdigest()
    mask,c=supervision(r)
    return thumb(x),np.stack([c,coarse(mask)])
with ThreadPoolExecutor(10) as pool:a,b=zip(*pool.map(prepare,rows))
pairs=list(near(a))
print('pairs',len(pairs),[(i,j,rows[i]['split'],rows[j]['split']) for i,j in pairs][:12])
assert not any(rows[i]['split']!=rows[j]['split'] for i,j in pairs)
for s in ('train','val','test'):
    v=[r for r in rows if r['split']==s]
    print(s,len(v),len({r['group'] for r in v}),sum(len(r['gt']) for r in v))
np.save(W/'targets.npy',np.stack(b))
save(W/'bm.json',rows)
metrics(fields=len(rows),near=len(pairs))
