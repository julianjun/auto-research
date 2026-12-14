"""Independent score and coordinate checks. No network calls."""
from dense_transfer.boxes import *
from dense_transfer.center import coords
from dense_transfer.geometry import mapmask
setup()
errs=[];pad=[];cros=[]
for r in R:
    for g in r['gt']:
        if 'cell' in g:
            m,v=mapmask(g['win'],g['poly'],r['w'],r['h'])
            assert int(m.sum())==g['area']
        for mode in ['896','448','up']:
            a,b=coords(r['idx'],mode);v=np.array(g['box'])
            errs.append(np.max(np.abs((a+v*b-a)/b-v)))
            x,y,u,w=a+v*b
            center=np.floor([(x+u)/2,(y+w)/2])+.5
            if ((center<a[:2])|(center>=a[:2]+np.array([r['w'],r['h']])*b[:2])).any():pad.append(mode)
assert len(set(s['group'] for s in S)&set(r['group'] for r in R if r['split']=='bq'))==0
print('geometry',max(errs),Counter(pad))
rows=[]
for name,inp in [('bloom',ROOT/'pred-A-bloom-896-896-17.npz'),('yolo',ROOT/'pred-yolo.npz')]:
    p=readboxes(inp)
    ap,bs=fastap(p,True)
    groups=sorted({R[i]['group'] for i in p})
    for draw in [0,1,17]:
        freq=bootmatrix(len(groups))[draw]
        # Assign a NEW image id to every repetition while retaining original stable tie order.
        sub={}
        for i,q in sorted(p.items()):
            for _ in range(freq[groups.index(R[i]['group'])]):
                sub[len(R)]=q;R.append(R[i])
        exact=coco(sub)
        rows.append(dict(name=name,draw=draw,images=len(sub),bootstrap=bs[draw],official=exact['ap'],absolute_gap=abs(bs[draw]-exact['ap'])))
        print(rows[-1],flush=True)
table(OUT/'check.csv',rows)
metrics(geometry=max(errs),padding=len(pad),max_ap_gap=max(r['absolute_gap'] for r in rows))
