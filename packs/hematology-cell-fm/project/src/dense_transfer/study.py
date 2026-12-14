from dense_transfer.common import *
from collections import defaultdict,Counter
R=read(ROOT/'locked.json')
S=read(ROOT/'support.json')
H=read('configs/dense-transfer/probes.json')
seeds=C['train_seeds']
names=C['backbones']
def setup():
    trace()
    print('probe',H,'locked',digest(ROOT/'locked.json'),'support',digest(ROOT/'support.json'),flush=True)
def fi(split):
    return [r['idx'] for r in R if r['split'] in split and r['use'] and r['det_ok']]
cells={g['cell']:(r,g) for r in R for g in r['gt'] if 'cell' in g}
def ci(split):
    return [c for c,(r,g) in cells.items() if r['split'] in split and r['use']]
def supports(kind,seed,k):
    return [s for s in S if s['kind']==kind and s['seed']==seed and s['position']<=k]
def macro(ids):
    # Aggregation within fields, then equal weight per known patient.
    lookup=defaultdict(lambda:defaultdict(list))
    for i,c in enumerate(ids):
        r,g=cells[c];lookup[r['group']][r['idx']].append(i)
    w=np.zeros((len(lookup),len(ids)))
    for i,fields in enumerate(lookup.values()):
        for a in fields.values():w[i,a]=1/(len(fields)*len(a))
    return w
def bootmatrix(n):
    return np.random.default_rng(H['boot_seed']).multinomial(n,[1/n]*n,C['bootstrap'])
def ci95(samples):
    return np.percentile(samples,[2.5,97.5],axis=0).tolist()
def interval(mean,bs,null=0):
    l,h=ci95(bs)
    p=min(1.,2*(1+min((bs<=null).sum(),(bs>=null).sum()))/(len(bs)+1))
    return dict(mean=mean,low=l,high=h,p=p)
def holm(rows):
    cur=0
    for i,r in enumerate(sorted(rows,key=lambda x:x['p'])):
        cur=max(cur,min(1.,r['p']*(len(rows)-i)));r['holm']=cur
def paired(v,base=None):
    if base is not None:v=v-base
    return interval(v.mean(),bootmatrix(len(v))@v/len(v))
def panel(title,label,columns,rows,caption,unit='%',priority='main',fn='panel.json'):
    save(OUT/fn,dict(priority=priority,title=title,label=label,unit=unit,columns=columns,rows=rows,caption=caption))
def sliced(ids):
    for label,test in [('normal',lambda r,g:g['cls']==7),('abnormal',lambda r,g:g['cls']==8),('span<3',lambda r,g:g['span']<3),('span3-6',lambda r,g:3<=g['span']<6),('span>=6',lambda r,g:g['span']>=6),('edge',lambda r,g:g['edge']),('interior',lambda r,g:not g['edge']),('isolated',lambda r,g:not g['contact']),('touch',lambda r,g:g['contact']),('one',lambda r,g:len(r['gt'])==1),('many',lambda r,g:len(r['gt'])>1)]:
        jj=[j for j,c in enumerate(ids) if test(*cells[c])]
        if jj:yield label,jj
