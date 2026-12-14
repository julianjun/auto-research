"""Train the intact official 11s detector. Only source train and source development enter this job."""
from dense_transfer.study import *
setup()
import torch
import socket
os.environ.update(ULTRALYTICS_NO_AUTOINSTALL='true',YOLO_AUTOINSTALL='false',YOLO_OFFLINE='true',WANDB_MODE='disabled')
# Network-disabled training. Local process communication stays available.
def audit(event,args):
    if event=='socket.connect' and isinstance(args[1],tuple) and args[1][0] not in ['127.0.0.1','::1','localhost']:
        raise ConnectionError('offline')
import sys
sys.addaudithook(audit)
root=ROOT.resolve()
out=OUT.resolve()
os.chdir(root/'weights')
from ultralytics import YOLO,settings
settings.update({k:False for k in ('sync','comet','clearml','hub','mlflow','neptune','raytune','tensorboard','wandb','dvc') if k in settings})
p=root/'weights/yolo11s.pt'
assert digest(p)=='85a76fe86dd8afe384648546b56a7a78580c7cb7b404fc595f97969322d502d5'
model=YOLO(str(p))
t=time.monotonic();times=[]
def timing(trainer):
    times.append(time.monotonic()-t)
    if len(times)>1:
        eta=(times[-1]-times[0])/(len(times)-1)*100
        print('elapsed / projected',times[-1],eta,flush=True)
        if (len(times)>=5 and eta>6900) or times[-1]>6900:
            trainer.stop=True
model.add_callback('on_fit_epoch_end',timing)
model.train(data=str(root/'ydata'/'cells.yaml'),epochs=100,imgsz=640,batch=16,device=0,seed=17,workers=6,
            project=str(out),name='native',cache='ram',plots=False,verbose=False)
rows=list(csv.DictReader(open(out/'native/results.csv')))
assert len(rows)>2
print('epochs',len(rows),'last epoch',rows[-1])
save(root/'yolo-run.json',dict(epochs=len(rows),path=str(out/'native/weights/best.pt')))
save(out/'metrics.json',dict(overall=dict(epochs=len(rows),seconds=time.monotonic()-t,peak_mb=torch.cuda.max_memory_allocated()/1048576)))
