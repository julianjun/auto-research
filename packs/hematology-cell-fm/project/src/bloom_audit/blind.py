from bloom_audit.morph import *
import base64
def url(x):
    buf=cv2.imencode('.png',cv2.cvtColor(x,cv2.COLOR_RGB2BGR))[1]
    return 'data:image/png;base64,'+base64.b64encode(buf).decode()
def deliver(batch,pairs):
    rng=np.random.default_rng(seed+ord(batch))
    hidden=[];pictures=[]
    for j,k in enumerate(rng.permutation(len(pairs))):
        a,b,record=pairs[k];swap=bool(rng.integers(2));qid=f'{batch}{j+1:02d}'
        assert a.shape==b.shape
        pictures.append([qid,url(b if swap else a),url(a if swap else b)])
        hidden.append(dict(code=qid,swapped=swap,**record))
    template=Path('scripts/bloom-audit/blind.html').read_text()
    html=template.replace('BATCH',batch).replace('PAIRS',json.dumps(pictures))
    (W.parent/f'blind-{batch.lower()}.html').write_text(html)
    table(W/f'key-{batch.lower()}.csv',hidden)
    table(E/f'blind-{batch.lower()}.csv',[dict(code=r['code'],outline='',color='',clarity='',size='',note='') for r in hidden])
    print('batch',batch,'n',len(pairs),Counter(r['kind'] for r in hidden))
