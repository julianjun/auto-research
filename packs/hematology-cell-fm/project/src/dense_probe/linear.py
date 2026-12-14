from .common import *
from torch import nn
import torch
import torch.nn.functional as F
import copy

def head(channels,ds,kind,seed):
    torch.manual_seed(seed)
    h=nn.Sequential(nn.Dropout2d(C['dropout']),nn.Identity() if kind=='nobn' else nn.BatchNorm2d(channels),
                    nn.Conv2d(channels,1+len(C['classes'][ds]),1))
    nn.init.normal_(h[-1].weight,std=.01)
    nn.init.zeros_(h[-1].bias)
    return h.cuda()

def loss(z,y):
    z=F.interpolate(z,y.shape[-2:],mode='bilinear',align_corners=False)
    return F.cross_entropy(z,y.long(),ignore_index=255)

def adapt(src,x,y,lr,seed,binary):
    torch.manual_seed(seed)
    model=copy.deepcopy(src).train()
    model[1].eval()
    optim=optimizer(model,lr)
    for i in range(C['steps_support']):
        optim.zero_grad(set_to_none=True)
        z=F.interpolate(model(x),y.shape[-2:],mode='bilinear',align_corners=False)
        if binary:z=torch.cat((z[:,:1],torch.logsumexp(z[:,1:],dim=1,keepdim=True)),dim=1)
        ce=F.cross_entropy(z,y.long(),ignore_index=255)
        ce.backward()
        optim.step()
    if isinstance(model[1],nn.BatchNorm2d):
        for k in ('running_mean','running_var','num_batches_tracked'):
            assert torch.equal(getattr(src[1],k),getattr(model[1],k))
    return model.eval()
def optimizer(m,lr):
    return torch.optim.AdamW(m.parameters(),lr=lr,weight_decay=C['weight_decay'],betas=tuple(C['betas']),fused=True)

import ctypes as ct
kernel=ct.CDLL(str((ROOT/'ce.so').resolve()))
kernel.backward_ce.argtypes=[ct.c_void_p]*6+[ct.c_int]*4
def bilinear_ce(z,y,den):
    z=z.contiguous()
    b,c,g,_=z.shape
    p=y.shape[-1]//g
    assert y.shape==(b,g*p,g*p) and p in (14,16)
    assert y.dtype==torch.uint8 and den.dtype==torch.int32 and z.dtype==torch.float32
    assert y.is_contiguous() and all(t.is_cuda for t in (z,y,den))
    grad=torch.zeros_like(z)
    v=torch.empty((b,g+1,g+1,8),device=z.device)
    err=kernel.backward_ce(torch.cuda.current_stream().cuda_stream,z.data_ptr(),y.data_ptr(),den.data_ptr(),
                           grad.data_ptr(),v.data_ptr(),b,c,g,p)
    if err:raise RuntimeError(f'CUDA loss error {err}')
    return v.sum(),grad

def train(cache,mask,ds,kind,seed,lr):
    y,valid=mask
    m=head(cache.ch,ds,kind,seed).train()
    opt=optimizer(m,lr)
    steps=max(C['min_steps'],C['epochs']*math.ceil(cache.n/cache.b))
    rng=np.random.default_rng(seed)
    order=np.concatenate([rng.permutation(cache.n) for _ in range(math.ceil(steps*cache.b/cache.n))])
    order=torch.from_numpy(order[:steps*cache.b].reshape(steps,cache.b))
    # All heads, model families and LR candidates of a seed receive the same minibatches.
    orders=order.cuda().unbind(0)
    ces=[]
    warm=math.ceil(C['warmup']*steps)
    for step,idx in enumerate(orders,1):
        scale=step/warm if step<=warm else 0.5*(1+math.cos(math.pi*(step-warm)/(steps-warm)))
        opt.param_groups[0]['lr']=lr*scale
        opt.zero_grad(set_to_none=True)
        x=cache.sample(order[step-1],idx)
        z=m(x)
        target=y.index_select(0,idx)
        count=valid.index_select(0,idx).sum(dtype=torch.int32)
        ce,grad=bilinear_ce(z,target,count)
        z.backward(grad)
        opt.step()
        ces.append(ce)
        del x,z
    vec=torch.stack(ces).cpu().numpy()
    assert np.isfinite(vec).all()
    return m.eval(),dict(steps=steps,warm=warm,loss_first=vec[0],loss_last=vec[-1],
                         loss_window=[np.mean(v) for v in np.array_split(vec,10)])

def fit(cache,mask,ds,kind,lr,selection,folder):
    from .bank import predict
    records=[];models={}
    def one(seed,rate):
        m,d=train(cache,mask,ds,kind,seed,rate)
        d.update(seed=seed,lr=rate)
        records.append(d)
        return m
    if lr is None:
        assert kind=='last'
        val,score=selection
        candidates={rate:one(C['seeds'][0],rate) for rate in C['lr']}
        zs=predict(val,candidates,[12])
        for row in records:row['val']=score.miou(zs[row['lr']])
        assert all(np.isfinite(r['val']) for r in records)
        lr=max(records,key=lambda r:(r['val'],-r['lr']))['lr']
        models[C['seeds'][0]]=candidates[lr]
        log(folder.name,ds,'validation',[(round(r['val'],5),r['lr']) for r in records],lr)
        del zs,candidates
    for seed in C['seeds']:
        if seed not in models:models[seed]=one(seed,lr)
    write(folder/f'fit-{ds}-{kind}.json',dict(source=ds,head=kind,chosen=lr,trials=records))
    # Preserve selected linear weights and BN buffers separately from the frozen backbone.
    np.savez(folder/f'head-{ds}-{kind}.npz',**{f'{seed}.{k}':v.cpu().numpy() for seed,m in models.items() for k,v in m.state_dict().items()})
    return models,lr
