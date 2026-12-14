from bloom_audit.cells import *
import torch
from concurrent.futures import ThreadPoolExecutor
note()
name=sys.argv[1]
rows=load('cell.json')
data=release()
z,names=kufiles()
enc=build_model(name)
def decode(i):
    r=rows[i]
    if r['split']=='ku':a=kuimage(z,names,r)
    else:a=Image.fromarray(pair(data,r)[0])
    assert hashlib.sha256(np.asarray(a)).hexdigest()==r['rgb']
    return resize(a)
features=[]
with ThreadPoolExecutor(8) as pool,torch.inference_mode():
    for i in range(0,len(rows),128):
        a=np.stack(list(pool.map(decode,range(i,min(i+128,len(rows))))))
        x=enc.forward(a,check=(i==0))[:,[3,1]].cpu().numpy()
        features.append(x)
        if i%2560==0:print(name,i)
X=np.vstack(features)
assert np.isfinite(X).all()
np.savez(W/f'cell-{name}.npz',feat=X,manifest=sha(W/'cell.json'))
if name=='bloom':metrics(images=len(rows))
