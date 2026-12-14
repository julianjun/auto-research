from bloom_audit.morph import *
from concurrent.futures import ProcessPoolExecutor
note()
rows=load('cell.json')
a=release()
def run(r):
    x,y=pair(a,r)
    return dict(id=r['id'],split=r['split'],label=r['label'],size=r['cell_size'],color=r['cytoplasm_colour'],anchors=anchors(x,y),**scale_info(x,y))
with ProcessPoolExecutor(12) as pool:out=list(pool.map(run,[r for r in rows if r['split']!='ku'],chunksize=24))
tr=[r for r in out if r['split']=='train' and r['anchors']]
od=np.array([r['anchors']['od'] for r in tr])
strength=np.linalg.norm(od,axis=2)
iqr=np.diff(np.quantile(np.log(strength[:,0]/strength[:,1]),[.25,.75]))[0]
axes=np.median(od,0)
axes/=np.linalg.norm(axes,axis=1,keepdims=True)
angle=np.arccos(axes[0]@axes[1])*180/np.pi
print('MGG',len(tr),axes,angle,iqr)
ab={}
for label in ['Monocyte','Lymphocyte']:
    x,y=[np.median([r['anchors']['ab'] for r in tr if r['color']==k and r['label']==label],0) for k in ['blue','purple blue']]
    ab[label]=y-x
print('ab',ab)
for split in ['train','val','test']:
    g=[r for r in out if r['split']==split]
    print(split,len(g),'anchors',sum(bool(r['anchors']) for r in g),'two',sum(r.get('n',0)>=2 for r in g),'safe',sum(len(r.get('safe',[]))>=2 for r in g))
save(W/'morph.json',out)
for d in (E,W):save(d/'axes.json',dict(axes=axes,iqr=iqr,angle=angle,ab=ab))
table(E/'coverage.csv',[dict(id=r['id'],split=r['split'],valid=bool(r['anchors']),count=r.get('n',0),safe=len(r.get('safe',[]))) for r in out])
metrics(angle=angle,train=len(tr),test_safe=sum(len(r.get('safe',[]))>=2 for r in out if r['split']=='test'))
