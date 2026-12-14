from bloom_audit.mil import *
from concurrent.futures import ProcessPoolExecutor
note();t=time.time()
(W/'heads').mkdir(exist_ok=True)
db={name:dataset(name,True) for name in C['models']}
def job(a):
    model,s,f=a
    u=train_heads(model,*db[model],s,f)
    print(a,'done',round(time.time()-t,1))
    return u
with ProcessPoolExecutor(10) as pool:
    fits=[r for rows in pool.map(job,[(model,s,f) for model in C['models'] for s in C['seed'] for f in range(5)]) for r in rows]
table(E/'dev.csv',fits);save(W/'fits.json',fits)
assert len(fits)==270
metrics(heads=len(fits),source_patients=82)
from bloom_audit.report import panel
vals=[]
for name in C['models']:
    for var in variants:
        rows=[r for r in fits if r['model']==name and r['variant']==var]
        v=np.average([r['brier'] for r in rows],weights=[sum(p['fold']==r['fold'] for p in db[name][0]['pat']) for r in rows])
        vals.append(dict(model=name,variant=var,brier=v))
table(E/'selection.csv',vals)
panel('仅训练端五折，早停选中的开发误差','Brier','',['DinoBloom','DINOv2'],[[var,*[round(r['brier'],5) for r in vals if r['variant']==var]] for var in variants],'各折按人数加权后平均三个种子。开发参与早停，供复核训练，不代表独立测试。','support')
