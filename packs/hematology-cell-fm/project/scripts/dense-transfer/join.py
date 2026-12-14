"""Pair detection and segmentation by exact GT identity. All original pixels stay local."""
from dense_transfer.masks import *
from dense_transfer.boxes import *
from dense_transfer.features import FeatureGrid
from zipfile import ZipFile
setup()
archive=ZipFile(DATA/'bm_cells49/raw/BMCELLS49.zip')
ids=ci('bq');w=macro(ids)
index={c:i for i,c in enumerate(ids)}
cache=[];rows=[];intervals=[];slices=[];ops={};draw={}
for det in [*names,'yolo']:
    for seed in (seeds if det!='yolo' else [17]):
        if det=='yolo':
            pp=readboxes(ROOT/'pred-yolo.npz');cut=read(ROOT/'cut-yolo.json')
        else:
            pp=readboxes(ROOT/f'pred-A-{det}-896-896-{seed}.npz')
            cut=torch.load(ROOT/f'det-A-{det}-896.pt',weights_only=False,map_location='cpu')[seed]['threshold']
        p={i:v[:100] for i,v in pp.items()}
        op,_,truth=operating(p,cut,True);ops[det,seed]=op
        assert [a['cell'] for a in truth]==ids
        for a in truth:
            if a['hit']:
                cache.append(dict(det=det,seed=seed,c=a['cell'],idx=a['idx'],pred=a['box'],win=window(a['box'][:4])))
print('matched windows',len(cache))
imgs={}
for i in {rr['idx'] for rr in cache}:
    b=archive.read(R[i]['path'])
    assert hashlib.sha256(b).hexdigest()==R[i]['sha256']
    imgs[i]=cv2.cvtColor(cv2.imdecode(np.frombuffer(b,np.uint8),cv2.IMREAD_COLOR|cv2.IMREAD_IGNORE_ORIENTATION),cv2.COLOR_BGR2RGB)
ims=np.stack([crop(imgs[a['idx']],a['win']) for a in cache])
save(OUT/'pairs.json',cache)
outdir=OUT/'cases';outdir.mkdir(exist_ok=True)
for seg in names:
    m=FeatureGrid(seg)
    weights=torch.load(ROOT/f'seg-A-{seg}.pt',weights_only=True,map_location='cpu')
    gold=read(ROOT/f'gold-A-{seg}.json')
    assert ids==gold['ids']
    with torch.autocast('cuda',dtype=torch.float16):
        x=torch.cat([m(ims[k:k+64])[12].half() for k in range(0,len(ims),64)]).float()
    for det in [*names,'yolo']:
        records=[]
        for j,seed in enumerate(seeds):
            checkpoint=seed if det!='yolo' else 17
            keep=[k for k,a in enumerate(cache) if a['det']==det and a['seed']==checkpoint]
            segmenter=net();segmenter.load_state_dict(weights[seed]);segmenter.eval()
            a=np.array(gold['dice'][j]);hit=np.zeros(len(ids));p=np.zeros(len(ids))
            if keep:
                raw=logits(segmenter,x,keep)
                masks=hard(raw)
                for l,k in enumerate(keep):
                    pair=cache[k];c=pair['c'];idx=index[c];hit[idx]=1.
                    p[idx]=score(c,masks[l],win=pair['win'],detail=False)
                    if seed==seeds[0] and (det==seg or det=='yolo'):draw[seg,det,c]=(pair,masks[l])
            v=np.stack([a,(1-hit)*a,hit*(a-p),p,hit],axis=1)
            assert np.max(np.abs(v[:,0]-v[:,1]-v[:,2]-v[:,3]))<1.e-9
            records.append(v)
        cols2=['known_box','miss_loss','shift_loss','pipeline','hit_rate']
        mean=np.mean(records,0);g=w@mean
        np.savez(OUT/f'{det}-{seg}.npz',ids=ids,values=np.array(records))
        row=dict(det=det,seg=seg,patients=len(w),**dict(zip(cols2,g.mean(0))),**paired(g[:,3]),per_blank=np.mean([v['per_blank'] for (n,s),v in ops.items() if n==det]))
        rows.append(row)
        print(row,flush=True)
        for label,ix in sliced(ids):
            mat=macro([ids[k] for k in ix])
            slices.append(dict(det=det,seg=seg,subset=label,patients=len(mat),targets=len(ix),**dict(zip(cols2,(mat@mean[ix]).mean(0)))))
        for j,c in enumerate(ids):
            for k,seed in enumerate(seeds):intervals.append(dict(det=det,seg=seg,cell=c,seed=seed,**dict(zip(cols2,records[k][j]))))
    del m,x
table(OUT/'summary.csv',rows);table(OUT/'per-cell.csv',intervals);table(OUT/'slices.csv',slices)
# Original image overlays served locally, no text identifying patients.
def outline(im,mask,xy,color):
    contours,_=cv2.findContours(mask.astype('uint8'),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
    cv2.drawContours(im,contours,-1,color,2,offset=xy)
def overlay(c,det,seg):
    r,g=cells[c]
    h,w0=imgs[r['idx']].shape[:2]
    x,y,d=g['win'];left=max(0,x-d//4);top=max(0,y-d//4);right=min(w0,x+d+d//4);bottom=min(h,y+d+d//4)
    im=imgs[r['idx']][top:bottom,left:right].copy()
    for xx in [True,False]:
        a,b=r['896'][:2];k,l=r['896'][2:];spacing=14*(w0/k if xx else h/l);offset=a*w0/k if xx else b*h/l
        v=np.rint(np.arange(65)*spacing-offset-(left if xx else top)).astype(int)
        temp=im.copy()
        for i in v:
            cv2.line(temp,(i,0) if xx else (0,i),(i,im.shape[0]) if xx else (im.shape[1],i),(70,110,165),1)
        im=cv2.addWeighted(im,.7,temp,.3,0)
    (u,v,_),mask=original(c);outline(im,mask,(u-left,v-top),(0,245,173))
    if (seg,det,c) in draw:
        pair,m=draw[seg,det,c]
        x,y,l=pair['win'];pred=cv2.resize(m,(l,l),interpolation=cv2.INTER_NEAREST_EXACT)
        outline(im,pred,(x-left,y-top),(255,125,8))
        i,j,l,t=np.rint(pair['pred'][:4]).astype(int);cv2.rectangle(im,(i-left,j-top),(l-left,t-top),(245,60,80),2)
    return cv2.resize(im,(260,260))
rng=np.random.default_rng(17)
catalog=[];mapping=[]
for n in names:
    for kind in ['miss','shift','reverse']:
        candidates=[]
        for c in ids:
            yy=(n,'yolo',c) in draw
            good=(n,n,c) in draw
            if kind=='miss' and not good and yy:candidates.append(c)
            if kind=='reverse' and good and not yy:candidates.append(c)
            if kind=='shift' and good and next(z['shift_loss'] for z in intervals if z['seed']==17 and z['det']==n and z['seg']==n and z['cell']==c)>.05:candidates.append(c)
        for c in rng.permutation(candidates)[:6]:
            r,g=cells[c];success=[d for d in ids if (n,n,d) in draw and (n,'yolo',d) in draw and cells[d][1]['cls']==g['cls'] and d!=c]
            if not success:continue
            def dist(d):
                a=cells[d][1];return (int(a['edge']!=g['edge'])+int(a['contact']!=g['contact']),abs(a['span']-g['span']))
            s=min(success,key=dist)
            order=[n,'yolo'];rng.shuffle(order)
            tile=np.vstack([np.hstack([overlay(k,det,n) for det in order]) for k in [c,s]])
            fn='sample-%03d.png'%len(catalog)
            assert cv2.imwrite(str(outdir/fn),cv2.cvtColor(tile,cv2.COLOR_RGB2BGR))
            catalog.append(dict(file=fn,cell=c,control=s,kind=kind,cls=g['cls'],span=g['span'],stratum_mismatch=dist(s)[0]))
            mapping.append(dict(file=fn,seg=n,left=order[0],right=order[1]))
table(OUT/'cases.csv',catalog);table(OUT/'key.csv',mapping)
def scoremain(n,d):return next(r['pipeline'] for r in rows if r['seg']==n and r['det']==d)
panel('同一批浆细胞，漏掉或框偏会损失多少','Dice',['真值框','漏检损失','框偏损失','自动串联','换 YOLO 框'],[[r['seg'],*[round(100*r[k],2) for k in ['known_box','miss_loss','shift_loss','pipeline']],round(100*scoremain(r['seg'],'yolo'),2)] for r in rows if r['det']==r['seg']],'39 位患者各自等权。漏检记零，命中重裁原图。YOLO 为一次完整训练。多报不进 Dice，另看无标注视野负担。')
metrics(**{n:scoremain(n,n) for n in names},pairs=len(catalog))
