from transfer.common import DATA as D,read,table,save,key,sha,metrics
from pathlib import Path
import csv,os,io,time,sys,json,zipfile,hashlib
from collections import Counter,defaultdict
import numpy as np
import cv2
from PIL import Image
cv2.setNumThreads(1)
W=Path('scratch/bloom-audit/work')
E=Path(os.environ['RH_EXP_DIR'])
C=json.loads(Path('configs/bloom-audit/audit.json').read_text())
seed=C['design_seed']
def load(n):
    return json.loads((W/n).read_text())
def note():
    print('run',os.environ['RH_EXP_ID'],C,{f.name:sha(f) for p in ['scripts/bloom-audit','src/bloom_audit'] for f in Path(p).glob('*.py')})
A=D/'apl-aml/raw'
H=D/'aml-hehr'
G=next((D/'blood_patient/sources/GenBloom').glob('24f088a*'))/'splits'
def arch():
    return zipfile.ZipFile(io.BytesIO(next(A.glob('*.zip')).read_bytes()))
def resize(p,s=224):
    w,h=p.size
    u,v=(s,s) if max(w,h)<=min(w,h)*C['aspect'] else (round(s*w/max(w,h)),round(s*h/max(w,h)))
    x=np.asarray(p.resize((u,v),Image.Resampling.BICUBIC))
    if u==v==s:return x
    a,b=(s-v)//2,(s-u)//2
    return np.pad(x,((a,s-v-a),(b,s-u-b),(0,0)),mode='edge')
def thumb(x):
    y=cv2.resize(x,(32,32),interpolation=cv2.INTER_AREA)
    z=cv2.resize(cv2.cvtColor(y,cv2.COLOR_RGB2GRAY),(9,8),interpolation=cv2.INTER_AREA)
    return y,int.from_bytes(np.packbits(z[:,1:]>z[:,:-1]).tobytes(),'little')
def near(thumbs):
    indexes=defaultdict(list)
    for i,(x,k) in enumerate(thumbs):
        cand=set()
        for b in range(4):
            g=b,(k>>(16*b))&65535
            cand.update(indexes[g]);indexes[g].append(i)
        for j in sorted(cand):
            y,l=thumbs[j]
            if (k^l).bit_count()<=3 and cv2.norm(x,y,cv2.NORM_L2)<=4*np.sqrt(x.size):
                yield i,j
v=np.arange(256,dtype=np.float32)/255
lin=np.where(v<=.04045,v/12.92,((v+.055)/1.055)**2.4)
lum=np.array(C['mix'],np.float32)
def color(x):
    l=lin[x]; y=l@lum
    a,b=np.percentile(y,[85,98])
    grad=cv2.magnitude(cv2.Sobel(y,-1,1,0),cv2.Sobel(y,-1,0,1))
    mask=(y>=a)&(y<=b)&(grad<=np.median(grad))&(x.max(2)<255)&(x.min(2)>0)
    if mask.sum()<64:return None
    r,g,b=l[mask].T
    return np.median(np.log(np.stack([r/g,b/g])),1).tolist()
def axis(m):
    t=np.array(m);e,U=np.linalg.eigh(np.cov(t.T))
    a=U[:,-1];a*=np.sign(a[np.flatnonzero(a)[0]])
    iqr=np.diff(np.quantile(t@a,[.25,.75]))[0]
    assert e[-1]>e[0] and iqr>1.e-8
    return dict(unit=a,iqr=iqr,delta=iqr*a,variance=e)
def build_model(name):
    from transfer.encoder import Encoder
    enc=Encoder(name)
    print('pos_embed',[(k,tuple(q.shape)) for k,q in enc.m.named_parameters() if 'pos_embed' in k or 'position_embeddings' in k])
    return enc
