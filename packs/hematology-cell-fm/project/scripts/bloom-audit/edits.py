from bloom_audit.morph import *
from concurrent.futures import ProcessPoolExecutor
note()
axes=load('axes.json');rows=load('cell.json');data=release()
meta={r['id']:r for r in load('morph.json')}
def run(i):
    r=rows[i]
    x,y=pair(data,r)
    info=meta[r['id']]
    scale=scale_set(x,y,info)
    local,aq=local_set(x,y,info,axes)
    stain,sq=stain_set(x,info,axes) if info['label'] in axes['ab'] else ({},{})
    edits={'scale':scale,'local':local,'stain':stain}
    batch=[(kind,k,resize(Image.fromarray(v))) for kind,e in edits.items() for k,v in e.items() if k not in ('zero','sham')]
    return i,batch,dict(id=r['id'],scale=len(scale),local=len(local),stain=len(stain),**aq,**sq)
t=time.time();imgs=[];idx=[];audit=[]
with ProcessPoolExecutor(12) as pool:
    for i,items,rec in pool.map(run,[i for i,r in enumerate(rows) if r['split']=='test'],chunksize=8):
        audit.append(rec)
        for kind,k,x in items:
            idx.append(dict(i=i,kind=kind,edit=k));imgs.append(x)
        if len(audit)%500==0:print(len(audit),len(imgs),time.time()-t)
for kind in ('scale','local','stain'):
    print(kind,Counter(r[kind] for r in audit))
assert len(idx)==len(imgs)
save(W/'edits.json',idx)
np.save(W/'edits.npy',np.stack(imgs))
table(E/'edits.csv',audit)
metrics(edits=len(idx),scale=sum(r['scale']>0 for r in audit),local=sum(r['local']>0 for r in audit),stain=sum(r['stain']>=5 for r in audit))
