from bloom_audit.cells import *
import torch
note();name=sys.argv[1];idx=load('edits.json')
x=np.load(W/'edits.npy')
assert len(x)==len(idx)
enc=build_model(name)
with torch.inference_mode():
    edits=np.vstack([enc.forward(x[i:i+128],check=(i==0))[:,3].cpu().numpy() for i in range(0,len(idx),128)])
assert np.isfinite(edits).all()
np.save(W/f'edit-{name}.npy',edits)
if name=='bloom':metrics(images=len(edits))
