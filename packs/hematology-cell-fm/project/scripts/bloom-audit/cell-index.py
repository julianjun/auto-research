from bloom_audit.cells import *
from concurrent.futures import ThreadPoolExecutor
note()
for f in [WB/'wbcattplus-main.zip',WB/'pbcseg_final_v1.tar',KU/'metadata_with_patient_level_splits.csv',KU/'dataset.zip']:verified(f)
with zipfile.ZipFile(WB/'wbcattplus-main.zip') as z:
    rows=list(csv.DictReader(io.StringIO(z.read('wbcattplus-main/dataset_txt/pbc_attr_v1_ccrop_all.csv').decode('utf-8-sig'))))
assert Counter(r['split'] for r in rows)==dict(train=6169,val=1030,test=3099)
kr=read(KU/'metadata_with_patient_level_splits.csv')
links={k.lower():k for k in cl}
links.update(segmented_neutrophil='Neutrophil',band_neutrophil='Neutrophil')
people={r['patient_id'] for r in kr if r['split']=='test' and r['patient_id'] not in ('unknown','')}
assert not people&{r['patient_id'] for r in kr if r['split']!='test'}
for r in kr:
    if r['patient_id'] in people and r['cell_type'] in links:
        rows.append(dict(img_name=r['image_name'],split='ku',label=links[r['cell_type']],person=key(r['patient_id'])[:12]))
assert len(rows)==10298+4898
data=release();z,names=kufiles()
pre=Path('scratch/transfer-plan/prep')
known={r['name']:r['rgb_sha256'] for ds in ['ku','att'] for r in read(pre/f'{ds}-inventory.csv')}
def process(r):
    k=r['img_name']
    if r['split']=='ku':x=np.asarray(kuimage(z,names,r))
    else:
        x,y=pair(data,r)
        assert known[k[:-4]+'_mask.png']==hashlib.sha256(y).hexdigest()
    r['rgb']=hashlib.sha256(x).hexdigest()
    assert known[k]==r['rgb']
    r['id']=key(k)[:14]
    return thumb(x)
with ThreadPoolExecutor(10) as pool:th=list(pool.map(process,rows))
print('decoded',len(rows))
parent=list(range(len(rows)))
def root(i):
    while parent[i]!=i:i=parent[i]
    return i
def link(i,j):
    u,v=root(i),root(j);parent[max(u,v)]=min(u,v)
for i,j in near(th):link(i,j)
orig={r['img_name'].replace('_ccrop',''):i for i,r in enumerate(rows) if r['split']!='ku'}
# Extra guard for known matches between underlying uncropped PBC fields.
seen={}
for r in read(pre/'pbc-inventory.csv'):
    k=r['name'];d=r['rgb_sha256']
    if k in orig:
        if d in seen:link(orig[k],seen[d])
        seen[d]=orig[k]
for r in read(pre/'pair-content.csv'):
    if r['a']==r['b']=='pbc' and int(r['inliers'])>=15 and float(r['aligned'])>=.9 and r['file_a'] in orig and r['file_b'] in orig:
        link(orig[r['file_a']],orig[r['file_b']])
gs=defaultdict(list)
for i,r in enumerate(rows):gs[root(i)].append(r)
keep=[];ex=[]
for items in gs.values():
    a=sorted(items,key=lambda t:(['ku','test','val','train'].index(t['split']),t['id']))
    if len(a)>1:
        assert all(x['split']!='ku' for x in a)
    reject=len({r['label'] for r in a})>1
    if not reject:keep.append(a[0])
    for b in a[int(not reject):]:ex.append(dict(id=b['id'],split=b['split'],group=a[0]['id'],conflict=reject))
print('excluded',len(ex),Counter(r['split'] for r in ex))
print('kept',Counter(r['split'] for r in keep))
assert len({r['rgb'] for r in keep})==len(keep)
save(W/'cell.json',keep);table(E/'excluded.csv',ex)
table(E/'counts.csv',[dict(split=k,label=l,n=v) for (k,l),v in Counter((r['split'],r['label']) for r in keep).items()])
metrics(included=len(keep),excluded=len(ex))
