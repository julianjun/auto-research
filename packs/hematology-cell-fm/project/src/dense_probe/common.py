import os, sys, csv, json, hashlib, time, zlib, math
from pathlib import Path
from collections import defaultdict, Counter
import numpy as np
import cv2
cv2.setNumThreads(1)
DATA=Path('/public/home/jjhe/dataset')
ROOT=Path('scratch/dense-fm-plan')
CACHE=ROOT/'inputs'
OUT=Path(os.environ['RH_EXP_DIR'])
CFG=Path('configs/dense_probe/probe.json')
C=json.loads(CFG.read_text())
MODELS={r['model']:r for r in json.loads((ROOT/'weights.json').read_text())['models']}
def read(p): return json.loads(Path(p).read_text())
def write(p,obj):
    p=Path(p)
    q=p.with_name(p.name+'.pending')
    q.write_text(json.dumps(obj,ensure_ascii=False,allow_nan=False,default=lambda v:v.tolist() if isinstance(v,(np.ndarray,np.generic)) else str(v)))
    q.replace(p)
def table(path,rows):
    rows=list(rows)
    if not rows:return
    with open(path,'w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(dict.fromkeys(k for r in rows for k in r)))
        w.writeheader();w.writerows(rows)
def digest(p):
    with open(p,'rb') as f: return hashlib.file_digest(f,'sha256').hexdigest()
def key(x):return hashlib.sha256(str(x).encode()).hexdigest()
def log(*x):print(time.strftime('%H:%M:%S'),*x,flush=True)
def base(ds):return ds.removesuffix('6')
def grid(ds):return 36 if base(ds) in ('bm','bb','uni') else 32
def label(y,ds):
    if ds=='wb':return np.array([0,1,2,0,0,1],np.uint8)[y]
    if ds=='bm':return (y!=0).astype('uint8')
    if ds=='bm6':return np.where(y==7,255,y).astype('uint8')
    return y
def dims(h,w,n):
    a,b=round(h*n/max(h,w)),round(w*n/max(h,w))
    return a,b,(n-a)//2,(n-b)//2
def resize(x,n,islabel=False):
    h,w=x.shape[:2]
    a,b,top,left=dims(h,w,n)
    y=cv2.resize(x,(b,a),interpolation=cv2.INTER_NEAREST if islabel else cv2.INTER_CUBIC)
    if a==b:return y
    return cv2.copyMakeBorder(y,top,n-a-top,left,n-b-left,cv2.BORDER_CONSTANT,value=255 if islabel else (124,116,104))
def decode(b,mode=1):
    x=cv2.imdecode(np.frombuffer(b,np.uint8),mode)
    if x is None:raise ValueError('unreadable image')
    return x
class Images:
    def __init__(self,d):
        self.ds=base(d)
        self.rows=read(CACHE/(self.ds+'.json'))
        self.pack=os.open(CACHE/(self.ds+'.pack'),os.O_RDONLY)
    def get(self,i,mask=False):
        r=self.rows[i]
        offset,size=r['mask' if mask else 'img']
        raw=os.pread(self.pack,size,offset)
        if mask:return np.frombuffer(zlib.decompress(raw),np.uint8).reshape(r['h'],r['w'])
        return decode(raw)[:,:,::-1].copy()
    def ids(self,split):return [i for i,r in enumerate(self.rows) if r['split']==split]
    def close(self):os.close(self.pack)
def save_meta():
    files=[p for s in ('src','scripts','configs') for p in Path(s+'/dense_probe').glob('*') if p.is_file()]
    write(OUT/'fingerprints.json',{str(p):digest(p) for p in files+[ROOT/'weights.json',ROOT/'protocol.md']})
