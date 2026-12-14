"""Read-only source fit check. No tuning or parameter updates."""
from dense_transfer.center import *
setup()
rows=[]
for name in names:
    st=torch.load(ROOT/f'det-A-{name}-896.pt',weights_only=False,map_location='cpu')
    ids=fi('ptpv')
    data=np.load(ROOT/f'{name}-896-12.npy',mmap_mode='r')
    x=torch.from_numpy(data[ids]).cuda()
    f=x,dict(zip(ids,range(len(ids))))
    for seed in seeds:
        m=center_head();m.load_state_dict(st[seed]['net']);m.eval()
        p=limit_boxes(predict(m,f,ids,'896'))
        for s in ['pt','pv']:
            sub={i:p[i] for i in fi(s)}
            a=fastap(sub)
            if s=='pv':assert abs(a['ap']-st[seed]['dev'])<1e-4
            row=dict(name=name,seed=seed,split=s,**a,**operating(sub,st[seed]['threshold']))
            rows.append(row);print(row,flush=True)
    del x,f
    table(OUT/'source.csv',rows)
def avg(n,s):return np.mean([r['ap'] for r in rows if r['name']==n and r['split']==s])
metrics(**{n:avg(n,'pt')-avg(n,'pv') for n in names})
panel('定位在源库训练图和独立开发图上差多少','AP',['源训练图','源开发图'],[[n,round(100*avg(n,'pt'),2),round(100*avg(n,'pv'),2)] for n in names],'只回看 PCMMD 锁定的原图和已训练的 896 轻头。开发图用于选学习率，训练图不能代替独立评测。',priority='support')
