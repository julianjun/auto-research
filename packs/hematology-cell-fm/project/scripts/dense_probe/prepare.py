"""T027 public releases to indexed, unmodified images and remapped masks."""
from dense_probe.common import *
import re, tarfile, zipfile
from itertools import combinations
import xml.etree.ElementTree as ET
from concurrent.futures import ProcessPoolExecutor
from pycocotools import mask as coco
def png(a):return cv2.imencode('.png',a,[cv2.IMWRITE_PNG_COMPRESSION,1])[1].tobytes()
def sha(a):return hashlib.sha256(a).hexdigest()
def grey(b):return decode(b,0)
def mapped(b,values):
    y=grey(b)
    lut=np.full(256,254,'u1')
    for k,v in values.items():lut[k]=v
    m=lut[y]
    assert m.max()!=254, np.unique(y)
    return m

def wb():
    data=DATA/'wbcatt_plus'
    s={x['img_name']:x['split'] for x in csv.DictReader(next(data.glob('data/*/*/dataset_txt/pbc_attr_v1_ccrop_all.csv')).open())}
    with tarfile.open(data/'raw/pbcseg_final_v1.tar','r|') as f:
        bufs={Path(p.name).name:f.extractfile(p).read() for p in f if p.isfile()}
    for n,sp in s.items():
        y=grey(bufs[n[:-4]+'_mask.png'])
        assert y.max()<=5
        yield n,bufs[n],y,sp,None,{}
def rb():
    root=DATA/'raabin-wbc/data/nucleus_cytoplasm_GT/GroundTruths_bmpformat'
    for folder in ['Train','Test']:
        for f in sorted((root/(folder+'_bmp')).glob('95-*.bmp')):
            m=mapped((root/(folder+'_GT_bmp')/f.name).read_bytes(),{0:0,100:2,255:1})
            assert 2 in m and 1 in m, f.name
            yield folder+'/'+f.name,png(decode(f.read_bytes())),m,None,f.name.split('_')[0],dict(parent=key(f.stem.rsplit('_',1)[0]))
def ssl(i):
    for f in sorted(next((DATA/'sslseg').glob('data/repository/*/Dataset '+i)).glob('*.bmp')):
        raw=grey(f.with_suffix('.png').read_bytes())
        lut=np.full(256,255,'u1')
        lut[[0,128,255]]=[0,1,2]
        m=lut[raw]
        yield f.name,f.read_bytes(),m,None,None,dict(unknown=int((m==255).sum()))
def krd():
    z=zipfile.ZipFile(DATA/'krd-wbc/raw/krd_wbc_v2.zip')
    def idx(n):return int(re.search(r'(\d+)\.',Path(n).name)[1])
    imgs={idx(s):s for s in z.namelist() if '/image/' in s}
    masks={idx(s):s for s in z.namelist() if '/mask/' in s}
    csv_rows=csv.DictReader(z.read(next(s for s in z.namelist() if s.endswith('.csv'))).decode('utf-8-sig').splitlines())
    keys=[int(re.search('[0-9]+',r['Image ID'])[0]) for r in csv_rows]
    assert set(imgs)==set(masks)==set(keys) and len(keys)==600
    for i,n in sorted(imgs.items()):yield Path(n).name,z.read(n),(grey(z.read(masks[i]))>=128).astype('u1'),None,None,{}
def seg():
    z=zipfile.ZipFile(DATA/'segpc_2021/raw/author Kaggle archive')
    for part,sp in [('train','dev'),('validation','test')]:
        fields={Path(n).stem:n for n in z.namelist() if '/'+part+'/' in n and '/x/' in n and n.lower().endswith('.bmp')}
        masks=defaultdict(list)
        for n in z.namelist():
            if '/'+part+'/' in n and '/y/' in n and n.lower().endswith('.bmp'): masks[Path(n).stem.split('_')[0]].append(n)
        assert set(masks)<=set(fields)
        for mid,n in sorted(fields.items()):
            if mid not in masks:continue
            x=decode(z.read(n));H,W=x.shape[:2]
            parent=sha(x)
            allmask=np.zeros((H,W),'uint16')
            single=[]
            for name in sorted(masks[mid]):
                a=grey(z.read(name))
                assert a.shape==(H,W)
                l,t,w,h=cv2.boundingRect(a)
                assert w*h
                box=a[t:t+h,l:l+w]
                assert np.isin(box,[0,20,40]).all(),np.unique(box)
                allmask[t:t+h,l:l+w]+=(box!=0).astype('uint16')
                single.append((name,l,t,w,h,box.copy()))
            for name,l,t,w,h,box in single:
                side=math.ceil(1.5*max(w,h))
                xl=l-(side-w)//2;yt=t-(side-h)//2
                xx=np.full((side,side,3),[104,116,124],'u1')
                y=np.full((side,side),255,'u1')
                x0,y0=max(xl,0),max(yt,0);x1,y1=min(W,xl+side),min(H,yt+side)
                xx[y0-yt:y1-yt,x0-xl:x1-xl]=x[y0:y1,x0:x1]
                r=(box//20).astype('u1')
                r[allmask[t:t+h,l:l+w]>(box>0).astype('uint16')]=255
                y[t-yt:t-yt+h,l-xl:l-xl+w]=r
                yield part+'/'+Path(name).name,png(xx),y,sp,parent,dict(origin=[xl,yt,side],box=[l,t,w,h],objects=len(single),field=mid)
def bb():
    z=zipfile.ZipFile(DATA/'bbbc041seg/raw/BBBC041Seg.zip')
    for n in sorted(z.namelist()):
        if '/Original/' not in n or not n.lower().endswith(('.png','.jpg')):continue
        y=grey(z.read(n.replace('/Original/','/Mask/').rsplit('.',1)[0]+'.png'))
        m=(y>=128).astype('u1')
        yield Path(n).name,z.read(n),m,None,None,{}
def bm():
    z=zipfile.ZipFile(DATA/'bm_cells49/raw/BMCELLS49.zip')
    xlsx=zipfile.ZipFile(DATA/'bm_cells49/metadata/five_fold_split.xlsx')
    fold={}
    for k in range(1,6):
        rows=ET.fromstring(xlsx.read('xl/worksheets/sheet%d.xml'%(2*k))).findall('.//{*}row')
        for row in rows[1:]:
            g,_,n=[x.text for x in row.iterfind('.//{*}t')]
            fold[Path(n.replace(chr(92),'/')).name]=(k,key(g))
    meta=json.load(z.open('annotation.json'))
    paths={Path(n).name:n for n in z.namelist() if n.endswith('.jpg')}
    ann=defaultdict(list)
    for a in meta['annotations']:ann[a['image_id']].append(a)
    cls=[0]+[7]*6+[1]*2+[7]+[2]*18+[3]*8+[4]*5+[5]*4+[6]*5
    assert len(cls)==50
    for im in meta['images']:
        aa=ann[im['id']]
        if not aa:continue
        n=im['file_name'];k,g=fold[n];h,w=im['height'],im['width']
        y=np.zeros((h,w),'u1')
        for a in aa:
            c=cls[a['category_id']]
            poly=a['segmentation']
            rle=coco.merge(coco.frPyObjects(poly,h,w))
            l,t,bh,bw=map(int,coco.toBbox(rle))
            r=y[t:t+bw,l:l+bh]
            q=coco.decode(rle)[t:t+bw,l:l+bh].astype(bool)
            r[q]=np.where((r[q]==0)|(r[q]==c),c,7)
        yield n,z.read(paths[n]),y,'test' if k==1 else 'val' if k==2 else 'train',g,dict(fold=k,objects=len(aa))
def hashes(x):
    tiny=cv2.resize(cv2.cvtColor(x,cv2.COLOR_BGR2GRAY),(32,32),interpolation=cv2.INTER_AREA)
    vec=[]
    for v in [tiny,tiny[:,::-1]]:
        for i in range(4):
            z=cv2.dct(np.rot90(v,i).copy().astype('f'))[:8,:8]
            vec.append(int.from_bytes(np.packbits(z>np.median(z)).tobytes(),'big'))
    return vec
def uni():
    z=zipfile.ZipFile(DATA/'univali_2026/raw/dataset-yolo.zip')
    names=sorted((n for n in z.namelist() if n.startswith('dataset-yolo/test/images/') and n.lower().endswith('.jpg')),key=lambda n:key((C['split_seed'],n)))
    used=[]
    for n in names:
        b=z.read(n);x=decode(b);h,w=x.shape[:2]
        y=np.zeros((h,w),'u1')
        obj,other=[],[]
        for line in z.read(n.replace('/images/','/labels/').rsplit('.',1)[0]+'.txt').decode().splitlines():
            if not line.strip():continue
            cl,*p=line.split()
            if len(p)<6:continue
            q=np.rint(np.array(p,'f').reshape(-1,2)*[w,h]).astype('i')
            (other if int(cl) in (0,5,13) else obj).append(q)
        if not obj:continue
        for poly in obj:cv2.fillPoly(y,[poly],1)
        for poly in other:cv2.fillPoly(y,[poly],255)
        hs=hashes(x)
        if any((a^b0).bit_count()<=8 for a in hs for b0 in used): continue
        used.append(hs[0])
        yield Path(n).name,b,y,'test',None,dict(objects=len(obj))
        if len(used)==500:break
def split(d,rows):
    # Link exact duplicates in a release before partitioning.
    link={}
    def root(x):
        while x in link:x=link[x]
        return x
    seen={}
    for r in rows:
        a,b=root(r['group']),root(seen.setdefault(r['sha'],r['group']))
        if a!=b:link[a]=b
    for r in rows:r['group']=root(r['group'])
    def reserve(pool,fraction,part):
        counts=Counter(r['group'] for r in pool)
        keys=sorted(counts,key=lambda g:key((d,g,C['split_seed'])))
        n=np.argmin(abs(np.cumsum([counts[g] for g in keys])-len(pool)*fraction))+1
        keep=set(keys[:n])
        for r in pool:
            if r['group'] in keep:r['split']=part
    if d in ('rb','ssl1','ssl2','bb','krd'):
        reserve(rows,0.8 if d=='krd' else 0.15 if d=='bb' else 0.2,'test')
    if d in ('rb','ssl1','ssl2','bb','seg'):
        reserve([r for r in rows if r['split'] in (None,'dev')],0.15/0.85 if d=='bb' else 0.2,'val')
    for r in rows:
        if r['split'] in (None,'dev'):r['split']='train'
    bygroup=defaultdict(list)
    for r in rows:bygroup[r['group']].append(r)
    for g,rr in bygroup.items():
        winner=max((r['split'] for r in rr),key=['train','val','test'].index)
        for r in rr:
            if r['split']!=winner:r['split']='excluded'
    counts=Counter((r['split'],r['sha']) for r in rows)
    for r in rows:r['weight']=1/counts[r['split'],r['sha']]
def prepare(d):
    meta=CACHE/(d+'.json')
    if meta.exists():return d
    tic=time.time()
    rows=[]
    source=ssl(d[-1]) if d.startswith('ssl') else globals()[d]()
    with (CACHE/(d+'.pack')).open('wb',buffering=1<<22) as f:
        for n,b,y,sp,g,extra in source:
            x=decode(b);h,w=x.shape[:2]
            assert y.shape==(h,w),(n,y.shape,x.shape)
            assert y.dtype==np.uint8
            vals=np.bincount(y.ravel(),minlength=256)
            idx=np.flatnonzero(vals)
            if not any(0<i<255 for i in idx):
                assert d=='seg',(n,idx)
                extra['invalid']='no unambiguous foreground after overlap masking'
                log('unscorable',n)
            hsh=sha(x)
            r=dict(name=n,h=h,w=w,group=g or hsh,sha=hsh,split=sp,release=sp,weight=1.,objects=1,counts={str(i):int(vals[i]) for i in idx})
            r.update(extra)
            for k,raw in [('img',b),('mask',zlib.compress(y,1))]:
                r[k]=(f.tell(),len(raw));f.write(raw)
            rows.append(r)
    split(d,[r for r in rows if 'invalid' not in r])
    for r in rows:
        if 'invalid' in r:r['split']='excluded'
    expected={'wb':10298,'rb':927,'ssl1':300,'ssl2':100,'seg':2633,'bm':2461,'bb':1328,'krd':600}
    assert len(rows)==expected.get(d,len(rows)) and rows,(d,len(rows))
    log(d,len(rows),Counter(r['split'] for r in rows),len({r['group'] for r in rows}),Counter((r['h'],r['w']) for r in rows).most_common(2),round(time.time()-tic,1))
    write(meta,rows)
    return d
def main():
    CACHE.mkdir(exist_ok=True)
    save_meta()
    ds=list(C['datasets'])
    with ProcessPoolExecutor(8) as pool:
        fut=[pool.submit(prepare,d) for d in ['bm','seg','bb','wb','rb','ssl1','ssl2','krd','uni']]
        errors=[]
        for job in fut:
            if job.exception():print(job.exception(),job.exception().__traceback__);errors.append(job)
        if errors:errors[0].result()
    sets={d:read(CACHE/(d+'.json')) for d in ds}
    overlaps=[]
    for a,b in combinations(ds,2):
        dup={r['sha'] for r in sets[a]} & {r['sha'] for r in sets[b]}
        if dup:log('cross-source',a,b,len(dup))
        overlaps.append(dict(left=a,right=b,shared_rgb_sha256=len(dup)))
        if dup:
            for d in (a,b):
                drop={r['group'] for r in sets[d] if r['sha'] in dup}
                for r in sets[d]:
                    if r['group'] in drop and r['split']!='test':r['split']='excluded'
                write(CACHE/(d+'.json'),sets[d])
    table(OUT/'overlaps.csv',overlaps)
    counts=[]
    for d,rr in sets.items():
        part={}
        for s in ['train','val','test','excluded']:
            r=[q for q in rr if q['split']==s]
            if not r:continue
            groups=set(row['group'] for row in r)
            if s!='excluded':
                for g in groups:assert part.setdefault(g,s)==s
            counts.append(dict(dataset=d,split=s,images=len(r),groups=len(groups),unique=len({x['sha'] for x in r})))
    log(counts)
    table(OUT/'splits.csv',counts)
    write(OUT/'metrics.json',{'overall':{'datasets':len(ds),'items':sum(x['images'] for x in counts if x['split']!='excluded')}})
if __name__=='__main__':main()
