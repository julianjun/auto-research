"""All-area instance AP on BM COCO fields with complete published plasma polygons.
Retain every box and confidence. The predicted mask is confined to the crop.
A geometrically disjoint crop has exactly zero intersection at every threshold,
so it needs no pixel inference. This never removes predictions or changes rank.
"""
from dense_transfer.masks import *
from dense_transfer.features import FeatureGrid
from dense_transfer.boxes import *
from pycocotools.coco import COCO
from pycocotools.cocoeval import COCOeval
from zipfile import ZipFile
setup()
archive=ZipFile(DATA/'bm_cells49/raw/BMCELLS49.zip')
def load(i):
    b=archive.read(R[i]['path']);assert hashlib.sha256(b).hexdigest()==R[i]['sha256']
    return cv2.cvtColor(cv2.imdecode(np.frombuffer(b,np.uint8),cv2.IMREAD_COLOR|cv2.IMREAD_IGNORE_ORIENTATION),cv2.COLOR_BGR2RGB)
imgs={i:load(i) for i in fi('bq') if R[i]['gt']}
assert all('cell' in g for i in imgs for g in R[i]['gt'])
def ap_mask(pred,mats):
    # COCO's all-area matching and accumulation use an explicit original-pixel IoU matrix.
    # Using the bbox preparation path only for image IDs and detection scores avoids
    # allocating a full canvas per empty or disjoint prediction. No size-specific AP.
    class MatrixEval(COCOeval):
        def computeIoU(self,imgId,catId):return mats[imgId]
    with contextlib.redirect_stdout(io.StringIO()):
        obj=COCO();anns=[];dets=[]
        for i,p in pred.items():
            assert np.all(np.diff(p[:,4])<=0)
            for g in R[i]['gt']:
                b=xywh(g['box']);anns.append(dict(image_id=i,category_id=1,id=len(anns)+1,bbox=b,area=b[2]*b[3],iscrowd=0))
            for b in p:dets.append(dict(image_id=i,category_id=1,bbox=xywh(b),score=float(b[4])))
        obj.dataset=dict(info={},images=[dict(id=i,height=R[i]['h'],width=R[i]['w']) for i in pred],annotations=anns,categories=[dict(id=1,name='plasma')])
        obj.createIndex()
        ev=MatrixEval(obj,obj.loadRes(dets),'bbox');ev.evaluate();ev.accumulate()
        pr=ev.eval['precision'][:,:,0,0,-1]
        return dict(mask_ap=pr.mean(),mask_ap50=pr[0].mean(),mask_ap75=pr[5].mean())
rows=[]
for name in names:
    model=FeatureGrid(name)
    weights=torch.load(ROOT/f'seg-A-{name}.pt',weights_only=True,map_location='cpu')
    for det in [name,'yolo']:
        for seed in seeds:
            p=readboxes(ROOT/('pred-yolo.npz' if det=='yolo' else f'pred-A-{det}-896-896-{seed}.npz'))
            p={i:v[:100] for i,v in p.items()}
            mats={i:np.zeros((len(v),len(R[i]['gt'])),float) for i,v in p.items()}
            check=ap_mask(p,{i:iou(v,gt(i)) for i,v in p.items()})
            assert abs(check['mask_ap']-fastap(p)['ap'])<1.e-5
            todo=[]
            for i in imgs:
                for j,b in enumerate(p[i]):
                    win=window(b[:4]);u,v,l=win;possible=[]
                    for k,g in enumerate(R[i]['gt']):
                        (x,y,d),_=original(g['cell'])
                        if u<x+d and x<u+l and v<y+d and y<v+l:possible.append((k,g['cell']))
                    if possible:todo.append((i,j,win,possible))
            m=net();m.load_state_dict(weights[seed]);m.eval()
            for start in range(0,len(todo),64):
                batch=todo[start:start+64]
                x=np.stack(list(pool.map(lambda a:crop(imgs[a[0]],a[2]),batch)))
                with torch.autocast('cuda',dtype=torch.float16):z=model(x)[12].half().float()
                with torch.no_grad():pred=hard(m(z))
                for (i,j,win,possible),mask in zip(batch,pred):
                    for k,c in possible:
                        dice=score(c,mask,win,detail=False)
                        mats[i][j,k]=dice/(2-dice)
            result=dict(seg=name,det=det,seed=seed,retained=sum(map(len,p.values())),computed=len(todo),**ap_mask(p,mats))
            print(result,flush=True);rows.append(result)
            table(OUT/'scores.csv',rows)
    del model
def report(seg,det):
    return np.mean([r['mask_ap'] for r in rows if r['seg']==seg and r['det']==det])
panel('计入多报后，自动分割的掩膜排序怎样','掩膜 AP',['自身轻头框','YOLO11s 框'],[[n,round(100*report(n,n),2),round(100*report(n,'yolo'),2)] for n in names],'BM 有标注的 506 幅原图，按检测分数保留至多 100 个，每个预测都计入。YOLO 为单次训练。',priority='normal')
metrics(**{n:report(n,n) for n in names})
