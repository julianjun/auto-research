from bloom_audit.base import *
from concurrent.futures import ThreadPoolExecutor,ProcessPoolExecutor
def folds():
    meta={r['Patient_ID']:r for r in read(A/'Images_metadata_table.csv')}
    byfold={}
    for f in range(5):
        splits={}
        for t in ['train','val','test']:
            rows=read(G/f'apl_aml/folds/data_fold_{f}/{t}.csv')
            ids=splits[t]={r['patient_files'] for r in rows}
            assert all(int(r['labels'])==int(meta[r['patient_files']]['Diagnosis']=='AML') for r in rows)
            assert all((meta[p]['Cohort']=='Validation')==(t=='test') for p in ids)
            if t=='val':
                for p in ids:
                    assert p not in byfold
                    byfold[p]=f
        assert sum(map(len,splits.values()))==len(set.union(*splits.values()))==106
        print('val',f,Counter(meta[p]['Diagnosis'] for p in splits['val']))
    assert len(byfold)==82
    return {p:dict(cohort='train' if p in byfold else 'time',y=int(r['Diagnosis']=='APL'),fold=byfold.get(p,-1),sub=r['Diagnosis']) for p,r in meta.items()}
def case(i):
    return key('t023'+i)[:10]
def raw(deep):
    patients=folds()
    files={}
    if deep:
        z=arch()
        for n in z.namelist():
            if not n.lower().endswith('.jpg'): continue
            parts=n.split('/');p=parts[0]
            sg='Signed slides' in parts
            if patients[p]['cohort']!='train' and ONLY:continue
            d=hashlib.sha256(z.read(n)).hexdigest()
            r=files.setdefault((p,d),dict(p=p,name=n,digest=d,types=set(),s=0,u=0))
            if sg:
                r['name']=n
                r['s']+=1;r['types'].add(parts[parts.index('Signed slides')+1].strip())
            else:r['u']+=1
        for r in files.values():
            a=r.pop('types')
            r['kind']=next(iter(a)) if len(a)==1 else ('conflict' if a else 'unknown')
        return sorted(files.values(),key=lambda r:patients[r["p"]]["cohort"]!="train"),patients,z
    test={r['patient_name'] for r in read(G/'aml_hehr/folds/data_fold_0/test.csv')}
    pats={}
    for l in next(H.glob('*.sums')).read_text().splitlines():
        md5,n=l.split(maxsplit=1)
        _,sub,p,b=n.split('/')
        if sub=='control':continue
        pats[p]=dict(cohort='hehr',y=int(sub=='PML_RARA'),fold=-1,sub=sub,nested=p in test)
        assert (p,md5) not in files or n!=files[p,md5]['name']
        item=files.setdefault((p,md5),dict(p=p,name=n,digest=md5,s=0,u=0,kind='unknown'))
        item['s']+=1
    assert len(pats)==129 and sum(r['nested'] for r in pats.values())==30
    return list(files.values()),pats,None
def process(arg):
    r,blob=arg
    if blob is None:
        blob=(H/r['name']).read_bytes()
        assert hashlib.md5(blob).hexdigest()==r['digest']
    try:a=Image.open(io.BytesIO(blob)).convert('RGB')
    except OSError:
        r.update(header=blob[:8].hex(),length=len(blob));return r,None
    x=np.asarray(a)
    r.update(size=a.size,rgb=hashlib.sha256(x).hexdigest(),color=color(x) if r['name'].endswith(('.jpg','.JPG')) else None)
    return r,thumb(x)
def main():
    note();t=time.time()
    pts={};rows=[];thumbs=[]
    bad=[]
    with ProcessPoolExecutor(max_workers=16) as pool:
        for deep in ([True] if ONLY else [True,False]):
            files,ps,z=raw(deep)
            if ONLY:ps={p:r for p,r in ps.items() if r['cohort']=='train'}
            assert not set(pts)&set(ps)
            pts.update(ps)
            for off in range(0,len(files),2000):
                for r,th in pool.map(process,((r,z.read(r['name']) if deep else None) for r in files[off:off+2000]),chunksize=16):
                    if th is None:bad.append(r);continue
                    rows.append(r);thumbs.append(th)
                if off%10000==0:print('decode',len(rows),round(time.time()-t,1))
    table(E/'unreadable.csv',bad);print('unreadable',len(bad),sum(r['s'] for r in bad),sum(r['u'] for r in bad))
    print('sizes',Counter(tuple(r['size']) for r in rows).most_common(10))
    pairs=list(near(thumbs))
    excluded=set()
    alerts=[]
    for i,j in pairs:
        a,b=rows[i],rows[j]
        alerts.append(dict(a=a['name'],b=b['name'],same_person=a['p']==b['p'],exact=a['rgb']==b['rgb']))
        if a['p']!=b['p']:excluded.update([i,j])
        else:excluded.add(max([i,j],key=lambda k:(not rows[k]['s'],rows[k]['digest'])))
    print('near',len(pairs),'excluded',len(excluded),'across',sum(not r['same_person'] for r in alerts))
    table(E/'near.csv',alerts)
    pats=sorted(pts,key=lambda p:({'train':0,'time':1,'hehr':2}[pts[p]['cohort']],case(p)))
    rng=np.random.default_rng(seed)
    bags=[];pid=[];group=defaultdict(list)
    for i,r in enumerate(rows):
        r['ok']=i not in excluded
        group[r['p']].append(i)
    for p in pats:
        ix=sorted(group[p],key=lambda i:rows[i]['digest'])
        clean=[i for i in ix if rows[i]['s'] and i not in excluded]
        pr=pts[p]
        if pr['cohort']!='hehr':
            cols=[rows[i]['color'] for i in clean if rows[i]['color'] is not None]
            assert cols
            pr.update(color=np.median(cols,axis=0),valid_color=len(cols))
        assert len(clean)>=C['bag'],(case(p),len(clean))
        bags.append([rng.choice(clean,C['bag'],replace=False) for _ in range(C['draws'])])
        pid.append(dict(**pr,p=p,id=case(p),idx=clean,raw=ix))
    assert len({r['id'] for r in pid})==len(pid)
    axes={str(f):axis([r['color'] for r in pid if r['cohort']=='train' and f!=r['fold']]) for f in [-1,0,1,2,3,4]}
    for f,a in axes.items():print('axis',f,a['unit'],a['iqr'])
    print('min signed',min(len(r['idx']) for r in pid),'patients',Counter(r['cohort'] for r in pid))
    name='source' if ONLY else 'mil'
    if not ONLY:
        assert len(pid)==235 and len(rows)+len(bad)>=17895 and len(pairs)==len(alerts)
        old=load('source.json')
        assert np.allclose(axes['-1']['delta'],old['axes']['-1']['delta'])
        assert np.array_equal(bags[:82],old['bags'])
    save(W/(name+'.json'),dict(pat=pid,rows=rows,bags=bags,axes=axes))
    save(E/'axis.json',axes)
    table(E/'cohort.csv',[dict(key=r['id'],cohort=r['cohort'],fold=r['fold'],count=len(r['idx']),eligible=r.get('valid_color','')) for r in pid])
    metrics(patients=len(pid),files=len(rows),excluded=len(excluded),seconds=time.time()-t)
ONLY=sys.argv[1]=='source'
main()
