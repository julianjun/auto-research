import os,sys,json,csv,hashlib,time
from pathlib import Path
import numpy as np
ROOT=Path("scratch/transfer-plan")
PRE=ROOT/"prep"
OUT=ROOT/"run"
DATA=Path("/public/home/jjhe/dataset")
CFG=Path("configs/transfer/frozen.json")
C=json.loads(CFG.read_text())
CL=C["classes"]
VIT=C["models"][:3]

def sha(path):
    with open(path,"rb") as f:
        return hashlib.file_digest(f,'sha256').hexdigest()

def key(x):
    return hashlib.sha256(str(x).encode()).hexdigest()

def save(p,obj):
    p=Path(p)
    tmp=p.with_suffix('.tmp-'+str(os.getpid()))
    tmp.write_text(json.dumps(obj,ensure_ascii=False,indent=2,allow_nan=False,default=lambda x:x.tolist()))
    tmp.replace(p)

def table(p,rows):
    rows=list(rows)
    with open(p,'w',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=list(dict.fromkeys(k for row in rows for k in row)))
        writer.writeheader()
        writer.writerows(rows)

def read(p):
    with open(p,newline="") as f:
        return list(csv.DictReader(f))

def metrics(**kw):
    save(Path(os.environ['RH_EXP_DIR'])/'metrics.json',dict(overall=kw))

def manifest(ds):
    return read(OUT/(ds+'.csv'))

def logconfig():
    print('config',C,sha(CFG))
    print('code',{p.name:sha(p) for root in ['src/transfer','scripts/transfer'] for p in Path(root).glob('*.py')})
