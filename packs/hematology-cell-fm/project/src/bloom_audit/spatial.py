from bloom_audit.base import *
from dense_transfer.geometry import field
import xml.etree.ElementTree as ET
BM=D/'bm_cells49/raw'
def archive():
    buf=(BM/'BMCELLS49.zip').read_bytes()
    assert hashlib.md5(buf).hexdigest()==json.loads((BM/'figshare_v2.json').read_text())['files'][0]['supplied_md5']
    return zipfile.ZipFile(io.BytesIO(buf))
def read_bm(z):
    for n in ('annotation.json','five_fold_split.xlsx'):
        assert sha(BM.parent/'metadata'/n)==hashlib.sha256(z.read(n)).hexdigest()
    with zipfile.ZipFile(io.BytesIO(z.read('five_fold_split.xlsx'))) as sp:
        def sheet(j):
            t=ET.fromstring(sp.read(f'xl/worksheets/sheet{j}.xml'))
            vals=[[v.text for v in row.findall('.//{*}t')] for row in t.findall('.//{*}row')[1:]]
            return {Path(p).name:i for i,_,p in vals}
        train,test,val=sheet(1),sheet(2),sheet(4)
    assert set(train.values()).isdisjoint(test.values()) and set(val.values())<set(train.values())
    ix={Path(n).name:n for n in z.namelist() if n.endswith('.jpg')}
    orig=json.loads(z.read('annotation.json'))
    a=defaultdict(list)
    for r in orig['annotations']:
        if r['category_id'] in (7,8):a[r['image_id']].append(dict(cat=r['category_id'],box=r['bbox'],poly=r['segmentation']))
    out=[]
    for im in orig['images']:
        n=im['file_name'];p=train.get(n,test.get(n))
        assert p==n.split('_')[0]
        mode='test' if n in test else 'val' if p in val.values() else 'train'
        out.append(dict(file=ix[n],group=key(p)[:12],split=mode,h=im['height'],w=im['width'],gt=a[im['id']],id=key(n)[:12]))
    return out
def rawbm(z,r):
    x=np.asarray(Image.open(io.BytesIO(z.read(r['file']))).convert('RGB'))
    assert x.shape[:2]==(r['h'],r['w'])
    return field(x,896)
def gt(r):
    m=np.zeros((r['h'],r['w']),np.uint8)
    masks=[]
    for o in r['gt']:
        a=np.zeros_like(m)
        for poly in o['poly']:cv2.fillPoly(a,[np.rint(np.reshape(poly,(-1,2))).astype(np.int32)],1)
        masks.append(a);m|=a
    return m,masks
def supervision(r):
    m,_=gt(r)
    x,y,u,v=r['geom']
    mask=np.zeros((896,896),np.float32)
    mask[y:y+v,x:x+u]=cv2.resize(m.astype(np.float32),(u,v),interpolation=cv2.INTER_AREA)
    ctr=np.zeros((64,64),np.float32)
    for obj in r['gt']:
        a,b,c,d=obj['box']
        ctr[int((y+(b+d/2)*v/r['h'])//14),int((x+(a+c/2)*u/r['w'])//14)]=1
    return mask,ctr
def coarse(m):
    return m.reshape(64,14,64,14).mean((1,3))
def move(x,d):
    return np.roll(x,d,axis=1) if not d else cv2.copyMakeBorder(x,0,0,max(0,d),max(0,-d),cv2.BORDER_REPLICATE)[:,max(0,-d):max(0,-d)+896]
def objects(r):
    a,b,w,h=r['geom']
    result=[]
    for i,o in enumerate(r['gt']):
        x,y,u,v=o['box']
        if min(x*w/r['w'],(r['w']-x-u)*w/r['w'])<21:continue
        result.append((i,x+u/2,y+v/2,min(u,v)*.25))
    return result
def peaks(r,m,shift,thr):
    a,b,w,h=r['geom']
    j,i=np.where((m>=thr)&(m==cv2.dilate(m,np.ones((3,3),np.uint8))))
    x=i*14+7-shift-a;y=j*14+7-b
    select=(x>=21)&(x<w-21)&(y>=0)&(y<h)
    return sorted(zip(m[j[select],i[select]],x[select]*r['w']/w,y[select]*r['h']/h),reverse=True)
def match(r,peaks):
    g=objects(r);used=set()
    for score,x,y in peaks:
        d=[(np.hypot(x-u,y-v),j) for j,u,v,tol in g if j not in used and np.hypot(x-u,y-v)<=tol]
        if d:
            j=min(d)[1];used.add(j)
            yield score,j
        else:yield score,-1
def restore(p,r,shift):
    a,b,w,h=r['geom']
    # All measurements exclude the same 21-pixel horizontal strip on each side.
    z=cv2.resize(p,(896,896),interpolation=cv2.INTER_LINEAR)
    z=np.roll(z,-shift,axis=1)[b:b+h,a:a+w].copy()
    z[:,:21]=0;z[:,-21:]=0
    return z
