"""Offline consistency checks over saved artifacts. No model execution or fitting."""
from transfer.common import *
import re

report=Path('research/baselines/frozen-transfer')
tables=report/'tables'
for p in list(report.glob('*.md'))+[report/'report.html']:
    links=re.findall('href="([^"]+)"',p.read_text()) if p.suffix=='.html' else re.findall(r'\]\(([^)]*)\)',p.read_text())
    assert all(l.startswith('https://') or (p.parent/l).exists() for l in links),p
def verify(prefix,items):
    for q,d in items.items():
        assert sha(prefix/q)==d,q
verify(tables,json.loads((report/'tables.json').read_text()))
locked=json.loads((OUT/'locked.json').read_text())
verify(OUT,locked['artifacts'])
assert sha(CFG)==locked['config'] and sha('src/transfer/heads.py')==locked['heads']
assert sha('src/transfer/encoder.py')==locked['encoder'] and sha('scripts/transfer/fit.py')==locked['fit']
verify(OUT/'predictions',json.loads((OUT/'prediction-index.json').read_text()))
if '--deep' in sys.argv:
    verify(OUT,json.loads((OUT/'inputs.json').read_text()))
    for name in ('source','external'):
        for r in read(OUT/f'encode-{name}.csv'):
            assert sha(OUT/(r['model']+'-'+r['domain']+'.npy'))==r['sha']
rows=read(tables/'classification.csv')
assert len(rows)==192
for r in rows:
    mat=np.asarray(json.loads(r['confusion']))
    assert mat.sum()==int(r['n'])
    assert abs(float(r['f1'])-np.mean(2*mat.diagonal()/(mat.sum(1)+mat.sum(0))))<1e-8
    assert float(r['lo'])<=float(r['hi'])
tr=read(tables/'transitions.csv')
assert len(tr)==320
for r in tr:
    m=np.array(json.loads(r['lr_to_alt']));c=CL.index(r['truth'])
    match=[s for s in rows if s['model']==r['model'] and s['dataset']==r['dataset']]
    a,= [s for s in match if s['primary']=='1']
    b,= [s for s in match if s['readout']==r['alt']]
    assert (m.sum(1)==json.loads(a['confusion'])[c]).all()
    assert (m.sum(0)==json.loads(b['confusion'])[c]).all()

# Check the post-hoc comparisons against the two original confusion matrices
# and the reported table, including the unweighted sensitivity analysis.
ly = {}
for r in rows:
    key = 'weighted' if r['primary']=='1' else r['readout']
    ly[r['dataset'],r['model'],key] = json.loads(r['confusion'])[CL.index('LY')]
changes = {}
for r in read(tables/'ly-rates.csv'):
    ds, model, base, outcome = (r[k] for k in ('dataset','model','base','outcome'))
    before, after = ly[ds,model,base], ly[ds,model,'nn']
    j = CL.index(outcome)
    assert sum(before)==sum(after)==int(r['n'])
    assert (before[j],after[j])==(int(r['lr_count']),int(r['nn_count']))
    delta = (after[j]-before[j])/sum(before)
    assert abs(delta-float(r['delta'])) < 1e-12
    changes[ds,model,base,outcome] = delta

def interval(r):
    values = [float(r[k])*100 for k in ('delta','lo','hi')]
    return ('{:+.2f} [{:.2f}, {:.2f}]'.format(*values)).replace('-', '−')

shown = {}
comparisons = read(tables/'ly-paired.csv')
for r in comparisons:
    ds, model, against, base, outcome = (r[k] for k in ('dataset','model','against','base','outcome'))
    delta = changes[ds,model,base,outcome] - changes[ds,against,base,outcome]
    assert abs(delta-float(r['delta'])) < 1e-12
    if (model,against,outcome)==('bloom','red','MO'):
        shown[ds,base] = interval(r)
assert len(changes)==200 and len(comparisons)==400
markdown = (report/'round-one.md').read_text()
for ds,name in {'ku':'KU','wbc':'WBCBench','cy':'CytologIA','mf':'Multi-focus'}.items():
    line = f"| {name} | {shown[ds,'weighted']} | {shown[ds,'unweighted']} |"
    assert line in markdown, line
    record, = [r for r in tr if (r['dataset'],r['truth'],r['model'],r['alt'])==(ds,'LY','bloom','nn')]
    matrix = np.array(json.loads(record['lr_to_alt']))
    lym, mono = CL.index('LY'), CL.index('MO')
    entering = matrix[:,mono].sum() - matrix[mono,mono]
    lost = matrix[lym,mono]
    net = matrix[:,lym].sum() - matrix[lym,:].sum()
    signed = f"{net:+d}".replace('-', '−')
    line = f"| {name} | {entering} | {lost} | {entering-lost} | {signed} |"
    assert line in markdown, line

for f in sorted((OUT/'initial').glob('*.csv')):
    a,b=read(f),read(OUT/f.name)
    assert len(a)==len(b)
    diffs=[(k,abs(float(r[k])-float(s[k]))) for r,s in zip(a,b) for k in r if r[k]!=s[k]]
    assert all(k in ['f1_lo','f1_hi'] and delta<.00024 for k,delta in diffs)
print('OK: linked files, model lock, anonymous index, tables, 192 scores, 320 transition matrices, 200 rates and 400 paired contrasts including the published table.')

