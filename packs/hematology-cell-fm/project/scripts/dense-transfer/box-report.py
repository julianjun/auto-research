from dense_transfer.boxes import *
from zipfile import ZipFile
import sys
setup()
origin=Path(sys.argv[1])
runs=[r for r in csv.DictReader(open(origin/'predictions.csv')) if int(r['selected'])]
assert len(runs)==72,len(runs)
z=ZipFile(DATA/'pcmmd/raw/PCMMD-MMDB-main.zip')
pinfo=csv.DictReader(z.read('MMDB-main/data/detection/patients/diagnosis.csv').decode().splitlines())
counts=Counter()
for r in R:
    if r['split']=='pq':counts[r['group']]+=len(r['gt'])
disputed={key('patient '+r['patient']) for r in pinfo if counts[key('patient '+r['patient'])]!=int(r['plasma_cells'])}
print('mismatched groups',len(disputed));assert len(disputed)==2
summary=[];slices=[];cases=[];primary={};deltas=[];boot={};changes=[];validation=[];hits={}
for direction in ['A','B']:
    for name in names:
        for tr,te in [('896','896'),('896','448'),('896','up'),('448','448')]:
            prefix=dict(direction=direction,name=name,train=tr,test=te)
            selected=[r for r in runs if all(r[k]==v for k,v in prefix.items())]
            assert len(selected)==3
            per=[];samples=[];target=[];srec=[];sap=[];blankbs=[]
            for r in selected:
                seed=int(r['seed']);thr=float(r['threshold'])
                pp=readboxes(ROOT/f'pred-{direction}-{name}-{tr}-{te}-{seed}.npz')
                pq={i:v[:100] for i,v in pp.items()}
                op,a,tg=operating(pq,thr,True)
                assert op['hits']==int(r['hits'])
                h=np.array([int(t['hit']) for t in tg])
                target.append(h)
                groups=sorted({R[i]['group'] for i in pq})
                mat=np.zeros((len(groups),a.shape[1]))
                for i,row in zip(pq,a):mat[groups.index(R[i]['group'])]+=row
                b=bootmatrix(len(groups))@mat
                srec.append(b[:,1]/np.maximum(1,b[:,0]))
                blankbs.append(b[:,4]/np.maximum(1,b[:,3]))
                if direction=='A':
                    ap,bs=fastap(pq,True)
                    assert abs(float(r['ap'])-ap['ap'])<1e-7
                    if te=='896' or seed==seeds[0]:
                        gold=coco(pq)
                        dif=max(abs(gold[k]-ap[k]) for k in gold)
                        print('COCO audit',name,tr,te,seed,dif,flush=True)
                        validation.append(dict(**prefix,seed=seed,max_delta=dif,**gold))
                        assert dif<1.e-5
                    ap['ap300']=fastap(pp,limit=300)['ap']
                    ap['positive_ap']=fastap({i:v for i,v in pq.items() if len(R[i]['gt'])})['ap']
                    ap['unmatched_half_weight']=.5*(a[a[:,0]>0,2].mean()+op['per_blank'])
                    sap.append(bs)
                    # Fraction of truth that can be recalled with an oracle cutoff.
                    ap['recall_at100']=operating(pq,0)['recall']
                    ap['recall_at300']=operating(pp,0)['recall']
                    op.update(ap)
                else:
                    op['recall_consistent8']=operating({i:v for i,v in pq.items() if R[i]['group'] not in disputed},thr)['recall']
                    for k,g in enumerate(groups):
                        cases.append(dict(**prefix,seed=seed,case_index=k+1,consistent=g not in disputed,marked=int(mat[k,0]),hits=int(mat[k,1]),leave_one_out=(op['hits']-mat[k,1])/max(1,op['targets']-mat[k,0])))
                    op.pop('unmatched_per_field')
                op['source_ap']=float(r['source_ap'])
                per.append(op)
            avg={k:np.mean([v[k] for v in per]) for k in per[0] if k!='threshold'}
            rlo,rhi=ci95(np.mean(srec,0));blo,bhi=ci95(np.mean(blankbs,0))
            row=dict(**prefix,**avg,recall_low=rlo,recall_high=rhi,per_blank_low=blo,per_blank_high=bhi,groups=len(groups))
            code=direction,name,tr,te
            sample=np.mean(sap,0) if sap else np.mean(srec,0)
            if sap:row['ap_low'],row['ap_high']=ci95(sample)
            summary.append(row);primary[code]=avg;boot[code]=sample
            hits[code]=np.stack(target)
            if direction=='A':
                ids=[a['cell'] for a in tg];assert ids==ci('bq')
                for label,j in sliced(ids):
                    slices.append(dict(**prefix,subset=label,units=len(macro([ids[k] for k in j])),n=len(j),recall=hits[code][:,j].mean()))
            else:
                gts=[g for i in pq for g in R[i]['gt']]
                for lab,cond in [('span<3',lambda g:g['span']<3),('span3-6',lambda g:3<=g['span']<6),('span>=6',lambda g:g['span']>=6)]:
                    j=[k for k,g in enumerate(gts) if cond(g)]
                    if j:slices.append(dict(**prefix,subset=lab,n=len(j),recall=hits[code][:,j].mean()))
            print('summary',row,flush=True)
    for tr,te in [('896','896'),('896','448'),('896','up'),('448','448')]:
        dd=[];metric='ap' if direction=='A' else 'recall'
        for n in names[:2]:
            k=(direction,n,tr,te);d=(direction,'dino',tr,te)
            diff=interval(primary[k][metric]-primary[d][metric],boot[k]-boot[d])
            dd.append(dict(direction=direction,name=n,train=tr,test=te,metric=metric,baseline='dino',**diff))
            changes.append(dict(direction=direction,name=n,train=tr,test=te,regained=(hits[k]>hits[d]).sum(1).mean(),lost=(hits[k]<hits[d]).sum(1).mean()))
        holm(dd);deltas+=dd
    for n in names:
        for other in ['448','up']:
            k=(direction,n,'896','896');d=(direction,n,'896',other)
            deltas.append(dict(direction=direction,name=n,train='896',test='896',metric=metric,baseline=other,**interval(primary[k][metric]-primary[d][metric],boot[k]-boot[d])))
    for n in names:
        k=(direction,n,"448","448");d=(direction,n,"896","896")
        gap=primary[k][metric]-primary[d][metric];db=boot[k]-boot[d]
        deltas.append(dict(direction=direction,name=n,train="448",test="448",metric=metric,baseline="896-matched",**interval(gap,db)))
        if n!="dino":
            a=(direction,"dino","448","448");b=(direction,"dino","896","896")
            deltas.append(dict(direction=direction,name=n,train="448",test="448",metric=metric,baseline="change-vs-dino",**interval(gap-primary[a][metric]+primary[b][metric],db-boot[a]+boot[b])))
for fn,tab in [('summary',summary),('slices',slices),('sensitivity',cases),('deltas',deltas),('changes',changes),('official',validation)]:table(OUT/(fn+'.csv'),tab)
panel('相同检测头，细节和输入尺寸中哪项影响更大','AP',['896 直接','448 放回 896','直接测 448','448 训练与测试'],[[n,*[round(100*primary['A',n,tr,te]['ap'],2) for tr,te in [('896','896'),('896','up'),('896','448'),('448','448')]]] for n in names],'PCMMD 到 BM 的发布标注，使用相同原图坐标与至多 100 个输出。病例反向只看已标召回，另表列出。')
metrics(**{n:primary['A',n,'896','896']['ap'] for n in names},max_gap=max(v['max_delta'] for v in validation))
