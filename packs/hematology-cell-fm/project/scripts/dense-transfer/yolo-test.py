from dense_transfer.boxes import *
from dense_transfer.geometry import *
from zipfile import ZipFile
import sys,torch
setup()
def audit(event,args):
    if event=='socket.connect' and isinstance(args[1],tuple) and args[1][0] not in ['127.0.0.1','::1','localhost']:
        raise ConnectionError('offline')
sys.addaudithook(audit)
from ultralytics import YOLO,settings
settings.update({k:False for k in ('sync','comet','clearml','hub','mlflow','neptune','raytune','tensorboard','wandb','dvc') if k in settings})
info=read(ROOT/'yolo-run.json')
assert info['epochs']==100
m=YOLO(info['path'])
archive=ZipFile(DATA/'bm_cells49/raw/BMCELLS49.zip')
def readimg(i):
    r=R[i]
    b=archive.read(r['path']) if r['ds']=='b' else (ROOT/'ydata'/'images'/'pv'/f'f{i}.jpg').read_bytes()
    assert hashlib.sha256(b).hexdigest()==r['sha256']
    a=cv2.imdecode(np.frombuffer(b,np.uint8),cv2.IMREAD_COLOR|cv2.IMREAD_IGNORE_ORIENTATION)
    assert a.shape[:2]==(r['h'],r['w'])
    return a
def pred(ids):
    boxes={}
    for k in range(0,len(ids),8):
        group=ids[k:k+8];imgs=[readimg(i) for i in group]
        res=m.predict(imgs,conf=.001,iou=.7,max_det=300,device=0,imgsz=640,verbose=False,save=False,project=str(OUT.resolve()),name='local')
        for i,z in zip(group,res):boxes[i]=z.boxes.data[:,:5].cpu().numpy()
        if k%120==0:print(k,len(ids))
    return boxes
def limited(p):return {i:b[:100] for i,b in p.items()}
dev=pred(fi('pv'));thr=workpoint(limited(dev))
print('source',thr,coco(dev))
start=time.time();q=pred(fi('bq'));elapsed=time.time()-start
storeboxes(ROOT/'pred-yolo.npz',q);save(ROOT/'cut-yolo.json',thr)
ap,bs=fastap(q,boot=True)
official=coco(q)
print('official',official,'fast',ap)
assert abs(official['ap']-ap['ap'])<1e-7
op,stats,details=operating(limited(q),thr,True)
summary=dict(**official,**op,ap300=coco(q,300)['ap'],aplow=ci95(bs)[0],aphigh=ci95(bs)[1],seconds=elapsed)
print(summary);save(OUT/'matched.json',details);table(OUT/'test.csv',[summary])
metrics(**summary)
panel('完整训练的单类专家换到 BM 后能找到多少','AP',[ 'AP','AP50','AP75','已标召回'],[['YOLO11s',*[round(summary[k]*100,2) for k in ['ap','ap50','ap75','recall']]]],'单次完整训练，COCO 监督预训练，BM 发布版本有标注的 506 幅图。与冻结探针的系统差异不能解释为预训练因果。',priority='normal')
