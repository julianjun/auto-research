"""Build private, auditable input matrices only from the named releases."""
from transfer.common import *
from collections import defaultdict,Counter
from concurrent.futures import ThreadPoolExecutor,ProcessPoolExecutor
from PIL import Image
import cv2,io,zipfile,tarfile
cv2.setNumThreads(1)
MAP=dict(basophil='BA',eosinophil='EO',lymphocyte='LY',monocyte='MO',
         seg_neutrophil='SNE',segmented_neutrophil='SNE',band_neutrophil='BNE')
MAP.update({k:k for k in CL+['SNE','BNE','NEUTROPHIL','PNN']})

def make(name,raw,group=None,**kw):
    sub=MAP[raw]
    return dict(name=name,raw=raw,sub=sub,label=sub if sub in CL else 'NEU',
                group=group or name,**kw)

def csvzip(ar,n):
    return list(csv.DictReader(io.StringIO(ar.read(n).decode('utf-8-sig'))))

def links(ds):
    for t in read(PRE/'pair-content.csv'):
        if t['a']==t['b']==ds and int(t['inliers'])>=C['near_min_inliers'] and float(t['aligned'])>=C['near_min_correlation']:
            yield t['file_a'],t['file_b']

def cluster(ds,rows):
    lookup={r['name']:r for r in rows}
    for a,b in links(ds):
        if a in lookup and b in lookup:
            assert lookup[a]['label']==lookup[b]['label']
            assert lookup[a]['group']==a and lookup[b]['group']==b
            lookup[a]['group']=lookup[b]['group']=min(a,b)
    assert len(rows)-len(set(r['group'] for r in rows))=={'pbc':2,'cy':163}[ds]

def pbc():
    files=defaultdict(list)
    for r in read(PRE/'pbc-inventory.csv'):
        n=r['name']; c=n.split('_')[0]
        if c in MAP:
            files[r['rgb_sha256']].append(make(n,c,sha=r['rgb_sha256']))
    kept=[];discard=[]
    for s,v in sorted(files.items()):
        v.sort(key=lambda r:r['name'])
        conflict=len({r['label'] for r in v})>1
        if not conflict:kept.append(v[0])
        for row in v[int(not conflict):]:
            discard.append(dict(**row,reason='conflict' if conflict else 'exact_duplicate'))
    table(OUT/'excluded-pbc.csv',discard)
    cluster('pbc',kept)
    rng=np.random.default_rng(C['split_seed'])
    dev=set()
    for cls in CL:
        groups=sorted({r['group'] for r in kept if r['label']==cls})
        dev.update(rng.permutation(groups)[:round(len(groups)*C['dev_fraction'])])
    with zipfile.ZipFile(DATA/'wbcatt_plus/raw/wbcattplus-main.zip') as ar:
        attrs=csvzip(ar,'wbcattplus-main/dataset_txt/pbc_attr_v1_ccrop_all.csv')
    vocab=list(attrs[0])[2:-2];assert len(vocab)==11
    byname={r['img_name'].replace('_ccrop.jpg','.jpg'):r for r in attrs}
    for r in kept:
        r['split']='dev' if r['group'] in dev else 'train'
        attr=byname[r['name']]
        assert {'Basophil':'BA','Eosinophil':'EO','Lymphocyte':'LY','Monocyte':'MO','Neutrophil':'NEU'}[attr['label']]==r['label']
        r.update({k:attr[k] for k in vocab})
    assert len(kept)==10283 and len(discard)==15
    return kept

def geom(box,w,h):
    a,b,c,d=box
    if not(0<=a<c<=w and 0<=b<d<=h):return dict(area='',offset='')
    return dict(area=(c-a)*(d-b)/(w*h),offset=float(np.hypot(a+c-w,b+d-h)/np.hypot(w,h)))

def resize(p):
    s=C['input'];w,h=p.size
    u,v=(s,s) if max(w,h)<=min(w,h)*C['aspect'] else (round(s*w/max(w,h)),round(s*h/max(w,h)))
    x=np.asarray(p.resize((u,v),Image.Resampling.BICUBIC))
    if u==v==s:return x
    a,b=(s-v)//2,(s-u)//2
    return np.pad(x,((a,s-v-a),(b,s-u-b),(0,0)),mode='edge')

def archive(ds):
    f=DATA/{"pbc":"acevedo-pbc/raw/acevedo_pbc_v1.zip","cy":"cytologia/cytologia_images.zip",
            "ku":"ku_optofil_pbc/raw/dataset.zip","mf":"multi_focus_wbc/raw/multi-focus-wbc-dataset.zip"}[ds]
    z=zipfile.ZipFile(io.BytesIO(f.read_bytes()))
    if ds=='pbc':z=zipfile.ZipFile(io.BytesIO(z.read(next(k for k in z.namelist() if k.endswith('.zip')))))
    return z

def readrows(ds,z):
    if ds=='pbc':return pbc()
    if ds=='ku':
        t=read(DATA/'ku_optofil_pbc/raw/metadata_with_patient_level_splits.csv')
        t=[r for r in t if r['patient_id'] not in ('','unknown') and r['cell_type'] in MAP]
        assert not {r['patient_id'] for r in t if r['split']=='test'} & {r['patient_id'] for r in t if r['split']!='test'}
        return [make(r['image_name'],r['cell_type'],r['patient_id']) for r in t if r['split']=='test']
    if ds=='wbc':
        import pyarrow.parquet as pq
        f=DATA/'wbcbench2026/pristine/phase2_test-00000-of-00001.parquet'
        return [make(r['image_id'],r['label'],r['patient_hash']) for r in pq.read_table(f,columns=['image_id','patient_hash','label']).to_pylist() if r['label'] in MAP]
    if ds=='cy':
        ann=defaultdict(list)
        dims={x['name']:(int(x['w']),int(x['h'])) for x in read(PRE/'cy-inventory.csv')}
        for x in read(DATA/'cytologia/cytologia_labels.csv'):ann[x['NAME']].append(x)
        rows=[];excluded=[]
        for n,v in ann.items():
            if len(v)!=1 or v[0]['class'] not in CL[:4]+['PNN']:continue
            t=v[0];g=geom([float(t[k]) for k in ['x1','y1','x2','y2']],*dims[n])
            if not g['area']:excluded.append(dict(name=n,reason='box_bounds'));continue
            rows.append(make(n,t['class'],**g))
        table(OUT/'excluded-cy.csv',excluded)
        cluster('cy',rows)
        return rows
    if ds=='mf':
        base='multi-focus-wbc-dataset/'
        slides={r['img_num']:r['slide_num'] for r in csvzip(z,base+'slide_number.csv')}
        rows=[]
        for t in csvzip(z,base+'labels.csv'):
            if t['label'] not in MAP:continue
            n=t['img_num'];a,b,w,h=[int(t[k]) for k in ('rel_x','rel_y','cell_roi_w','cell_roi_h')]
            rows.append(make(n,t['label'],slides[n],**geom((a,b,a+w,b+h),200,200)))
        return rows

def process(ds):
    start=time.monotonic()
    z=archive(ds) if ds!='wbc' else None
    rows=sorted(readrows(ds,z),key=lambda t:t['name'])
    n=len(rows);ng=len(set(x['group'] for x in rows))
    assert (n,ng)==dict(pbc=(10283,10281),ku=(4898,55),cy=(19934,19771),wbc=(14931,148),mf=(15975,119))[ds],(ds,n,ng)
    assert n==len({x['name'] for x in rows})
    if ds=='wbc':
        import pyarrow.parquet as pq
        z={r['image_id']:r['image']['bytes'] for batch in pq.ParquetFile(DATA/'wbcbench2026/pristine/phase2_test-00000-of-00001.parquet').iter_batches(batch_size=512) for r in batch.to_pylist()}
    elif ds!='mf':
        paths={Path(x).name:x for x in z.namelist() if x.lower().endswith('.jpg') and not x.startswith('__MACOSX')}
    expected={r['name']:r['rgb_sha256'] for r in read(PRE/(ds+'-inventory.csv'))}
    if ds=='mf':
        stacks=sorted(range(n),key=lambda i:key(rows[i]['name']))[:C['focus_stacks']]
        fmap={x:j for j,x in enumerate(stacks)}
        stackviews=np.empty((len(stacks),10,224,224,3),dtype=np.uint8)
        scores=np.empty((n,10),dtype=np.float64)
    result=np.empty((n,224,224,3),dtype=np.uint8)
    def decode(i):
        t=rows[i];k=t['name']
        if ds=='mf':
            images=[]
            for j in range(10):
                name=f'{k}_{j}.jpg'
                rgb=Image.open(io.BytesIO(z.read('multi-focus-wbc-dataset/'+name))).convert('RGB')
                assert hashlib.sha256(rgb.tobytes()).hexdigest()==expected[name]
                scores[i,j]=cv2.Laplacian(np.asarray(rgb.convert('L')),cv2.CV_64F,ksize=1).var()
                images.append(rgb)
                if i in fmap:stackviews[fmap[i],j]=resize(rgb)
            j=int(scores[i].argmax())
            t.update(best=j,stack_index=fmap.get(i,-1),sha=expected[f'{k}_{j}.jpg'])
            result[i]=resize(images[j])
        else:
            buf=z[k] if ds=='wbc' else z.read(paths[k])
            img=Image.open(io.BytesIO(buf)).convert('RGB')
            t['sha']=hashlib.sha256(img.tobytes()).hexdigest()
            assert t['sha']==expected[k]
            result[i]=resize(img)
    with ThreadPoolExecutor(12 if ds=='mf' else 6) as pool:list(pool.map(decode,range(n)))
    assert len({x['sha'] for x in rows})==n
    table(OUT/(ds+'.csv'),rows)
    np.save(OUT/ds,result)
    if ds=='mf':
        np.save(OUT/'focus',stackviews.reshape(-1,224,224,3))
        np.save(OUT/'laplacian',scores)
        assert np.array_equal(result[stacks],stackviews[np.arange(len(stacks)),scores[stacks].argmax(1)])
    print(ds,'n',n,'groups',ng,Counter(x['label'] for x in rows),'split',Counter(x.get('split','external') for x in rows),sha(OUT/(ds+'.csv')),'seconds',round(time.monotonic()-start,1))
    if ds=='pbc':masks(rows)
    return n

def masks(rows):
    with tarfile.open(DATA/'wbcatt_plus/raw/pbcseg_final_v1.tar') as ar:
        src={Path(t.name).name:ar.extractfile(t).read() for t in ar if t.isfile() and t.name.endswith(('.jpg','.png'))}
    def cc(k):
        k=k['name'].replace('.jpg','_ccrop')
        image=Image.open(io.BytesIO(src[k+'.jpg'])).convert('RGB')
        mask=np.asarray(Image.open(io.BytesIO(src[k+'_mask.png'])))
        assert image.size==mask.shape==(360,360)
        # Fractional patch coverage, merging vacuoles into cytoplasm before any pooling.
        frac=np.stack([cv2.resize(x.astype('f'),(16,16),interpolation=cv2.INTER_AREA).ravel() for x in [mask==2,(mask==1)|(mask==5),mask==4,mask==0]])
        assert np.all(frac[:2].sum(1)>0)
        return resize(image),frac
    with ThreadPoolExecutor(6) as pool: imgs,frac=zip(*pool.map(cc,rows))
    np.save(OUT/'ccrop',np.stack(imgs));np.save(OUT/'regions',np.stack(frac))
    print('paired ccrop',len(imgs))

if __name__=='__main__':
    logconfig()
    todo=sys.argv[1:] or ['pbc','ku','wbc','cy','mf']
    with ProcessPoolExecutor(len(todo)) as pool:counts=dict(zip(todo,pool.map(process,todo)))
    if all((OUT/(d+'.csv')).exists() for d in ['pbc']+C['external']):
        sets=[{x['sha'] for x in manifest(d)} for d in ['pbc']+C['external']]
        assert sum(map(len,sets))==len(set.union(*sets))
    save(OUT/'inputs.json',{p.name:sha(p) for p in OUT.iterdir() if p.suffix in {'.npy','.csv'}})
    metrics(**counts)
