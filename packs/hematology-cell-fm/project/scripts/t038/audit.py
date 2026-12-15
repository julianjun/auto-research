"""Read only the registered score tables and private prediction files; print counts/errors only."""
import csv,sys
from pathlib import Path
from collections import Counter
import numpy as np
from sklearn.metrics import f1_score,roc_auc_score,balanced_accuracy_score
def read(f):
    with f.open(newline='') as x:return list(csv.DictReader(x))
def check(output,private):
    rows=read(output/'scores.csv')
    idx={(a['model'],a['task'],a['metric']):float(a['value']) for a in rows}
    n=0;errors=[];seen={}
    def verify(key,code,value):
        if not np.isfinite(value):raise ValueError(code)
        errors.append(abs(idx[key+(code,)]-value))
    for m in sorted({a['model'] for a in rows}):
        if output.name.startswith('EXP-114-'):
            tasks={k[1] for k in idx if k[0]==m and k[2]=='ECE' and '.within' not in k[1]}
            assert len(tasks)==12
        elif output.name.startswith('EXP-115-'):tasks={'Haemorasis','BM-cases'}
        else:raise ValueError('Use a classification or MIL directory')
        for t in tasks:
            b=np.load(private/(m+t+'.npz'))
            y=b['y'];p=b['prob'].astype(float)
            assert np.max(np.abs(p.sum(1)-1))<2e-6 and np.isfinite(p).all()
            assert np.array_equal(y,seen.setdefault(t,y)) or t in ('Haemorasis','BM-cases')
            label=p.argmax(1);n+=1
            verify((m,t),'f1',f1_score(y,label,average='macro'))
            verify((m,t),'BA',balanced_accuracy_score(y,label))
            if 'ids' in b:
                assert len(set(b['ids']))==len(y) and len(y) in (69,441)
                verify((m,t),'auc',roc_auc_score(y,p,multi_class='ovr',average='macro'))
            else:
                key=t.split('.')[0]+'.'+t.split('.')[1]
                assert np.array_equal(b['index'],seen.setdefault(key,b['index']))
                if '.heavy.' in t:
                    counts=sorted(Counter(y).values())
                    assert counts[0]==counts[-2] and counts[-1]==16*counts[0]
                hits=label==y
                conf=np.max(p,axis=1)
                bins=np.minimum((conf.astype('float32')*15).astype(int),14)
                val=sum(abs((conf[bins==j]-hits[bins==j]).sum()) for j in range(15))/len(y)
                verify((m,t),'ECE',val)
                verify((m,t),'NLL',-np.log(np.clip(p[np.arange(len(y)),y],1e-30,1)).mean())
                verify((m,t),'Brier',(p**2).sum(1).mean()-2*p[np.arange(len(y)),y].mean()+1)
    print('prediction matrices',n,'verified statistics',len(errors),'maximum difference',max(errors))
    assert max(errors)<1e-5
if __name__=='__main__':
    check(Path(sys.argv[1]),Path(sys.argv[2]))

