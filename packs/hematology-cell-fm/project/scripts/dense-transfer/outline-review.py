"""Predeclared intersection slices with paired matched and reverse case strips."""
from dense_transfer.masks import *
import sys
setup()
source=Path(sys.argv[1]);rng=np.random.default_rng(17)
cache=np.load(ROOT/'cells.npy')
allrows=[];stats=[];cases=[];keys=[]
folder=OUT/'examples';folder.mkdir(exist_ok=True)
for direction,split in [('A','bq'),('B','ptpv')]:
    ids=ci(split)
    ref=read(ROOT/f'ellipse-{split}.json');assert ref['ids']==ids
    ell=np.array(ref['scores'])[:,0]
    for n in names:
        def readmetric(l):
            v=np.load(source/f'{direction}-{n}-{l}-scores.npz')
            assert ids==list(v['ids']);return v['scores']
        def readpred(l):
            z=torch.from_numpy(np.load(source/f'{direction}-{n}-{l}.npy')).float()
            return hard(z)
        deep=readmetric(12);mid=readmetric(6)
        dm=deep.mean(0);mm=mid.mean(0)
        for label,ix in sliced(ids):
            if label not in ['isolated','touch']:continue
            mat=macro([ids[k] for k in ix])
            v1,v2,ve=mat@dm[ix,0],mat@mm[ix,0],mat@ell[ix]
            diff=v2-v1
            loo=(diff.sum()-diff)/(len(diff)-1) if len(diff)>1 else diff
            stats.append(dict(direction=direction,name=n,slice=label,n=len(ix),groups=len(mat),dice12=v1.mean(),dice6=v2.mean(),ellipse=ve.mean(),b2_12=(mat@dm[ix,3]).mean(),b2_6=(mat@mm[ix,3]).mean(),area12=(mat@dm[ix,5]).mean(),area6=(mat@mm[ix,5]).mean(),loo_low=loo.min(),loo_high=loo.max(),**paired(diff)))
        p12,p6=readpred(12),readpred(6)
        for j,c in enumerate(ids):
            r,g=cells[c]
            allrows.append(dict(direction=direction,name=n,cell=c,span=g['span'],contact=g['contact'],cls=g['cls'],dice12=dm[j,0],dice6=mm[j,0],ellipse=ell[j]))
        score12=deep[0,:,0];score6=mid[0,:,0]
        def match_score(j,k):
            r,g=cells[ids[j]];t,h=cells[ids[k]]
            return (int(g['cls']!=h['cls']),int(g['contact']!=h['contact'])+int(g['edge']!=h['edge']),abs(g['span']-h['span']))
        # Diagnostic examples use a fixed seed. Rank within each direction and report
        # the actual scores instead of inventing a task success criterion.
        success=np.flatnonzero(score12>np.percentile(score12,75))
        for kind,idx in [('low',np.flatnonzero(score12<=np.percentile(score12,10))),('reverse',np.flatnonzero((score12-score6)>.02))]:
            for j in rng.permutation(idx)[:6]:
                k=min([i for i in success if i!=j],key=lambda i:match_score(j,i))
                order=[12,6];rng.shuffle(order)
                def tile(i):
                    c=ids[i];x=cache[c,:,:,:3].copy()
                    def overlay(pred):
                        out=x.copy()
                        for mask,color in [(cache[c,:,:,3],(0,245,173)),(pred,(255,100,5))]:
                            lines,_=cv2.findContours(mask,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
                            cv2.drawContours(out,lines,-1,color,1)
                        return out
                    return np.hstack([x,*[overlay((p12 if l==12 else p6)[i]) for l in order]])
                fn=f'sample-{len(cases):03d}.png'
                assert cv2.imwrite(str(folder/fn),cv2.cvtColor(np.vstack([tile(j),tile(k)]),cv2.COLOR_RGB2BGR))
                cases.append(dict(file=fn,direction=direction,kind=kind,cell=ids[j],control=ids[k],class_mismatch=match_score(j,k)[0],other_mismatch=match_score(j,k)[1]))
                keys.append(dict(file=fn,name=n,center=order[0],right=order[1],dice12=score12[j],dice6=score6[j],reference=score12[k]))
table(OUT/'cells.csv',allrows);table(OUT/'slices.csv',stats);table(OUT/'cases.csv',cases);table(OUT/'key.csv',keys)
main=[r for r in stats if r['slice']=='touch']
print(main,flush=True)
panel('邻近浆细胞框相交时，换层后勾边怎样变化','Dice',['到 BM 末层','到 BM 第六层','到 PCMMD 末层','到 PCMMD 第六层'],[[n,*[round(100*next(r[k] for r in main if r['name']==n and r['direction']==d),2) for d in ['A','B'] for k in ['dice12','dice6']]] for n in names],'按同类框相交分层，不保证组织接触。BM 只有 7 人。已看主结果后核对切片，不能独立验证。',priority='support')
metrics(examples=len(cases),bm_delta=main[0]['mean'],bm_low=main[0]['low'],bm_high=main[0]['high'])
