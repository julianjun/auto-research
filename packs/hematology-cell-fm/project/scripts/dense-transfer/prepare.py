"""Create an auditable link from each instance to its author-provided parent field."""
from dense_transfer.geometry import *
from collections import Counter,defaultdict
from zipfile import ZipFile
import xml.etree.ElementTree as ET
import io,unicodedata,concurrent.futures as cf
trace()
start=time.time()
def nfc(x):return unicodedata.normalize('NFC',x)
zb=ZipFile(DATA/'bm_cells49/raw/BMCELLS49.zip')
zp=ZipFile(DATA/'pcmmd/raw/PCMMD-MMDB-main.zip')
assert zp.comment.startswith(b'56a99718')
paths={nfc(k):k for k in zp.namelist()}
def readp(k):return zp.read(paths[k])
zd=ZipFile(io.BytesIO(zb.read('five_fold_split.xlsx')))
def sheet(n):
    xml=ET.fromstring(zd.read('xl/worksheets/sheet%d.xml'%n))
    rows=[[v.text for v in row.findall('.//{*}t')] for row in xml.findall('.//{*}row')[1:]]
    return {Path(p).name:i for i,_,p in rows}
bt,bq,bd=sheet(1),sheet(2),sheet(4)
assert set(bt.values()).isdisjoint(bq.values()) and set(bd.values()).issubset(bt.values())
print('Reading BM COCO',flush=True)
raw=json.loads(zb.read('annotation.json'))
bi={Path(k).name:k for k in zb.namelist() if k.lower().endswith('.jpg')}
anns=defaultdict(list)
for a in raw['annotations']:anns[a['image_id']].append(a)
records=[];source={}
for im in raw['images']:
    nm=im['file_name'];pid=bt.get(nm,bq.get(nm))
    assert pid==nm.split('_')[0]
    subtype='q' if nm in bq else 'v' if nm in bd else 't'
    rr={'ds':'b','split':'b'+subtype,'group':key('b'+pid),'path':bi[nm],'h':im['height'],'w':im['width'],'all':len(anns[im['id']]),'gt':[]}
    for a in anns[im['id']]:
        if a['category_id'] not in [7,8]:continue
        x,y,w,h=a['bbox']
        rr['gt'].append(dict(box=[x,y,x+w,y+h],cls=a['category_id'],poly=a['segmentation'],ann=a['id']))
    records.append(rr)
pre='MMDB-main/data/detection/'
sp={};masks=defaultdict(list)
for i in range(1,6):
    for f in readp(pre+f'split_{i}.txt').decode('utf-8-sig').splitlines():
        if not f.strip():continue
        k=nfc(Path(f.strip()).name)
        assert k not in sp
        sp[k]=i
for k in paths:
    if '/segmentation/plasma cells/masks/' in k and k.endswith('.json'):masks[Path(k).stem.rsplit('_p_',1)[0]].append(k)
for k in sorted(paths):
    if not k.startswith(pre) or '/images/' not in k or not k.lower().endswith('.jpg'):continue
    nm=Path(k).name
    if '/patients/' in k:
        group=key(Path(k).parts[-3]);subtype='q'
    else:
        group=key(k);subtype='v' if sp[nm]==1 else 't'
    label=readp(k.replace('/images/','/labels/')[:-4]+'.txt').decode('utf-8-sig')
    boxes=[list(map(float,l.split())) for l in label.splitlines() if l.strip()]
    records.append({'ds':'p','split':'p'+subtype,'group':group,'path':k,'all':len(boxes),'boxes':boxes,'gt':[]})
print('Release inputs',len(records),len(sp),len(masks),Counter(r['split'] for r in records))
assert len(records)==2466+512+344 and len(sp)==512
for i,r in enumerate(records):r.update(idx=i,fid=key(r['path']))
def decode(b):
    im=cv2.imdecode(np.frombuffer(b,np.uint8),cv2.IMREAD_COLOR|cv2.IMREAD_IGNORE_ORIENTATION)
    return cv2.cvtColor(im,cv2.COLOR_BGR2RGB)
def pcmmd(r,rgb):
    h,w=rgb.shape[:2];r.update(h=h,w=w)
    for j,(c,xc,yc,bw,bh) in enumerate(r.pop('boxes')):
        if c!=0:continue
        x1,y1,x2,y2=(xc-bw*.5)*w,(yc-bh*.5)*h,(xc+bw*.5)*w,(yc+bh*.5)*h
        r['gt'].append(dict(box=[x1,y1,x2,y2],cls=0,ann=j))
    if r['split']=='pq':return
    for k in sorted(masks[Path(r['path']).stem]):
        d=json.loads(readp(k))
        small=decode(readp(k.replace('/masks/','/images/')[:-5]+'.jpg'))
        ch,cw=small.shape[:2]
        assert (ch,cw)==(d['imageHeight'],d['imageWidth'])
        res=[]
        for g in r['gt']:
            x,y,u,v=g['box']
            if max(abs((u-x)-cw),abs((v-y)-ch))>1.001:continue
            x0=max(0,round(x)-5); y0=max(0,round(y)-5)
            piece=rgb[y0:round(v)+6,x0:round(u)+6]
            if piece.shape[0]<ch or piece.shape[1]<cw:continue
            score=cv2.matchTemplate(piece,small,cv2.TM_CCOEFF_NORMED)
            _,corr,_,(dx,dy)=cv2.minMaxLoc(score)
            res.append((corr,x0+dx,y0+dy,g))
        res.sort(key=lambda v:-v[0])
        if not res or res[0][0]<C['min_crop_correlation'] or (len(res)>1 and res[0][0]-res[1][0]<C['min_correlation_margin']):
            r.setdefault('unresolved',[]).append([k,res[0][0] if res else None]);continue
        corr,x,y,g=res[0]
        assert 'poly' not in g
        poly=[(np.array(v['points'])+[x,y]).tolist() for v in d['shapes'] if v['shape_type']=='polygon' and v['label']=='plasma_cell']
        if not poly:r.setdefault('unresolved',[]).append([k,'label']);continue
        g.update(poly=poly,mask_src=k,origin=[x,y],alignment=corr)
arrays={s:np.lib.format.open_memmap(ROOT/f'f{s}.npy','w+',dtype=np.uint8,shape=(len(records),s,s,3)) for s in C['field_sizes']}
seg=np.lib.format.open_memmap(ROOT/'cells.npy','w+',dtype=np.uint8,shape=(2600,224,224,5))
icons=np.empty((len(records),64,64),np.float32)
def process(r):
    b=zb.read(r['path']) if r['ds']=='b' else readp(r['path'])
    r['sha256']=hashlib.sha256(b).hexdigest()
    rgb=decode(b)
    if r['ds']=='p':pcmmd(r,rgb)
    h,w=rgb.shape[:2]
    assert (h,w)==(r['h'],r['w'])
    i=r['idx']
    for s in C['field_sizes']:
        data,coord=field(rgb,s)
        arrays[s][i]=data;r[str(s)]=coord
    icons[i]=cv2.resize(cv2.cvtColor(data,cv2.COLOR_RGB2GRAY),(64,64),interpolation=cv2.INTER_AREA)
    out=[]
    for g in r['gt']:
        x,y,u,v=g['box']
        assert -1e-3<=x<u<=w+.001 and -1e-3<=y<v<=h+.001,(i,g['box'])
        g['span']=min(u-x,v-y)*64/max(w,h)
        g['edge']=min(x,y,w-u,h-v)<=1
        g['contact']=any(min(u,a['box'][2])>max(x,a['box'][0]) and min(v,a['box'][3])>max(y,a['box'][1]) for a in r['gt'] if a is not g)
        if 'poly' not in g:continue
        win=window(g['box'])
        mm,vv=mapmask(win,g['poly'],w,h)
        if mm.sum()<10:r.setdefault('unresolved',[]).append([g['ann'],'empty']);continue
        g.update(win=win,area=int(mm.sum()))
        cell=crop(rgb,win)
        binary=np.stack([cv2.resize(z,(224,224),interpolation=cv2.INTER_NEAREST_EXACT) for z in [mm,vv]],-1)
        out.append((g,np.concatenate([cell,binary],-1)))
    return out
n=0
with cf.ThreadPoolExecutor(max_workers=10) as pool:
    for j,rows in enumerate(pool.map(process,records)):
        for g,a in rows:
            g['cell']=n;seg[n]=a;n+=1
        if j%300==0:print(j,n,'elapsed',round(time.time()-start),flush=True)
seg.flush()
for a in arrays.values():a.flush()
save(ROOT/'mapped.json',records)
ic=icons.reshape(len(records),-1);ic-=ic.mean(1)[:,None];ic/=np.maximum(1e-8,np.linalg.norm(ic,axis=1,keepdims=True))
near=np.argwhere(np.triu(ic@ic.T>.965,k=1))
print('near candidates',len(near))
save(ROOT/'near.json',near)
quarantine=set()
for i,j in near:
    r,t=records[i],records[j]
    if r['split']!=t['split'] or r['group']!=t['group']:
        quarantine.update([int(i),int(j)])
    else:quarantine.add(int(j))
for r in records:
    r['use']=r['idx'] not in quarantine
    if r['ds']=='b' and not r['all']:r['det_ok']=False
    else:r['det_ok']=True
assert len({r['sha256'] for r in records if r['use']})==sum(r['use'] for r in records)
summary=[]
for part in ['pt','pv','pq','bt','bv','bq']:
    rr=[r for r in records if r['split']==part and r['use']]
    gs=[g for r in rr for g in r['gt']]
    cs=[g['alignment'] for g in gs if 'alignment' in g]
    row=dict(split=part,fields=len(rr),groups=len(set(r['group'] for r in rr)),positive=sum(bool(r['gt']) for r in rr),boxes=len(gs),cells=sum('cell' in g for g in gs),unresolved=sum(len(r.get('unresolved',[])) for r in rr),excluded_from_det=sum(not r['det_ok'] for r in rr),min_r=min(cs) if cs else None)
    print(row);summary.append(row)
save(ROOT/'manifest.json',records);table(OUT/'partitions.csv',summary)
metrics(fields=len(records),paired_cells=n,quarantined=len(quarantine),near_pairs=len(near))
