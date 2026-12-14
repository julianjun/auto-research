"""Read-only cross-check of panel cells and paired deltas against per-image counts."""
from dense_probe.common import *
from dense_probe.analysis import data

def rows(path):
    with path.open() as f:return list(csv.DictReader(f))
def check(root,report):
    values={}
    for r in rows(report/'scores.csv'):
        src,dst,shots,kind,model=[r[k] for k in ('src','dst','shots','head','model')]
        tag=(src,dst,shots,kind)
        with np.load(root/model/('stats-'+'-'.join(tag)+'.npz')) as z:
            weights=np.array([data(dst)[j]['weight'] for j in z['ids']])
            s=z['stats'].astype('float64')
        assert len(weights)==int(r['n_images']) and len(s)==int(r['n_seeds'])
        num,pred,gt=np.einsum('n,snki->isk',weights,s[...,:3])
        union=pred+gt-num
        v=np.nanmean(np.divide(num,union,where=union>0,out=np.full_like(num,np.nan)),axis=-1)*100
        assert abs(v.mean()-float(r['mIoU']))<1.e-6
        assert abs(v.std(ddof=1)-float(r['mIoU_sd']))<1.e-6
        values[tag,model]=v
    for file in ['paired','change']:
        p=report/(file+'.csv')
        if not p.exists():continue
        for r in rows(p):
            s,d,n,h,m,ref=[r[k] for k in ('src','dst','shots','head','model','ref')]
            def diff(head):return values[(s,d,n,head),m]-values[(s,d,n,head),ref]
            v=diff(h) if file=='paired' else diff(h)-diff('last')
            assert abs(v.mean()-float(r['mIoU']))<1.e-6 and abs(v.std(ddof=1)-float(r['mIoU_sd']))<1.e-6
    panel=read(report/'panel.json')
    assert all(len(a)==1+len(panel['columns']) for a in panel['rows'])
    for a in panel['rows']:
        all_vals={round(round(v.mean(),6),2) for (tag,m),v in values.items() if m==a[0]}
        assert all(v is None or v in all_vals for v in a[1:])
    print('Checked native per-image counts, mean, SD, differences and panel for',len(values),'records')
if __name__=='__main__':
    root,=Path('experiments').glob(sys.argv[1]+'-*')
    report,=Path('experiments').glob(sys.argv[2]+'-*')
    check(root,report)
