"""Descriptive only. No truth-based filtering or correction of the predictions."""
from dense_transfer.boxes import *
from zipfile import ZipFile
import sys
setup()
data=json.loads(ZipFile(DATA/'bm_cells49/raw/BMCELLS49.zip').read('annotation.json'))
labels={c['id']:c['name'] for c in data['categories']}
index={Path(r['path']).name:r['idx'] for r in R if r['split']=='bq'}
lookup={v['id']:index[v['file_name']] for v in data['images'] if v['file_name'] in index}
others=defaultdict(list)
for a in data['annotations']:
    if a['image_id'] in lookup and a['category_id'] not in (7,8):
        x,y,w,h=a['bbox']
        others[lookup[a['image_id']]].append([x,y,x+w,y+h,a['category_id']])
rows=[];classes=[];out=[]
runs=[r for r in csv.DictReader(open(Path(sys.argv[1])/'predictions.csv')) if r['selected']=='1' and r['train']==r['test']]
for d in ['A','B']:
    for name in [*names,*(['yolo'] if d=='A' else [])]:
        for scale in (['640'] if name=='yolo' else ['896','448']):
            run=[]
            for seed in (seeds if name!='yolo' else [17]):
                if name=='yolo':pred=readboxes(ROOT/'pred-yolo.npz');cut=read(ROOT/'cut-yolo.json')
                else:
                    pred=readboxes(ROOT/f'pred-{d}-{name}-{scale}-{scale}-{seed}.npz')
                    cut=float(next(r['threshold'] for r in runs if r['name']==name and r['train']==scale and r['direction']==d and int(r['seed'])==seed))
                nums=Counter();hist=Counter()
                for i,b in pred.items():
                    p=b[:100];op=p[p[:,4]>=cut];mat=match(i,op)
                    nums['gt']+=len(R[i]['gt']);nums['hit']+=int((mat>=0).sum())
                    nums['cover100']+=int((match(i,p)>=0).sum())
                    nums['cover300']+=int((match(i,b)>=0).sum())
                    nums['center25_100']+=int((match(i,p,.25,True)>=0).sum())
                    nums['center50_100']+=int((match(i,p,.50,True)>=0).sum())
                    if d=='B':continue
                    ex=op[mat<0];nums['unmatched']+=len(ex)
                    cats=np.array(others[i],float).reshape(-1,5)
                    if not len(cats) or not len(ex):continue
                    q=iou(ex,cats[:,:4])
                    for j in np.flatnonzero(q.max(1)>=.5):hist[int(cats[q[j].argmax(),4])]+=1
                if d=='A':
                    nums['other_cell']=sum(hist.values())
                    for c,count in hist.items():classes.append(dict(name=name,scale=scale,seed=seed,category=c,label=labels[c],count=count))
                row={**nums,**{k+'_rate':nums[k]/nums['gt'] for k in ['hit','cover100','cover300','center25_100','center50_100']}}
                if d=='A':row['other_match_rate']=nums['other_cell']/max(1,nums['unmatched'])
                run.append(row);rows.append(dict(direction=d,name=name,scale=scale,seed=seed,**row))
            row=dict(direction=d,name=name,scale=scale,**{k:np.mean([v[k] for v in run]) for k in run[0]})
            print(row);out.append(row)
table(OUT/'runs.csv',rows);table(OUT/'summary.csv',out);table(OUT/'overlaps.csv',classes)
main=[r for r in out if r['scale']=='896']
panel('放开置信度以后，候选框能盖住多少已标目标','已标召回',['源工作点','前 100 框','前 300 框','前百中心命中'],[[r['name']+(' 到 BM' if r['direction']=='A' else ' 到病例'),*[round(100*r[k],2) for k in ['hit_rate','cover100_rate','cover300_rate','center25_100_rate']]] for r in main],'只核原已解码候选。中心容差为真值短边四分之一。撤掉阈值仅作上界诊断，不能当成新的部署阈值。',priority='support')
metrics(**{r['name']:r['cover100_rate'] for r in main if r['direction']=='B'})
