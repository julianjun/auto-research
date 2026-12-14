from dense_transfer.boxes import *
import torch
from torch import nn
import torch.nn.functional as F
from torchvision.ops import nms
cfg=H['det']
def center_head():
    c=cfg['channels']
    # Shared nonlinear single-resolution readout. No direct RGB branch.
    m=nn.Sequential(nn.Conv2d(384,c,1,bias=False),nn.GroupNorm(8,c),nn.SiLU(),
                    nn.Conv2d(c,c,3,padding=1,bias=False),nn.GroupNorm(8,c),nn.SiLU(),nn.Conv2d(c,5,1))
    with torch.no_grad():
        m[-1].bias.copy_(torch.tensor([-3.,.5,.5,1.5,1.5]))
    return m.cuda().to(memory_format=torch.channels_last)
def coords(i,mode):
    r=R[i]
    x,y,w,h=r['448' if mode=='up' else str(mode)]
    f=(2 if mode=='up' else 1)/14
    return np.array([x,y,x,y])*f,np.array([w/r['w'],h/r['h']]*2)*f
def size(mode):return 32 if str(mode)=='448' else 64
def fields(name,mode):
    # Transfer once per grid, reuse the frozen half-precision tensor for all fits.
    raw=np.load(ROOT/f'{name}-{mode}-12.npy')
    ids=read(ROOT/f'{name}-{mode}-ids.json')
    assert raw.shape==(len(ids),384,size(mode),size(mode)) and ids==sorted(ids)
    return torch.from_numpy(raw).cuda(),dict(zip(ids,range(len(ids))))
def targets(mode):
    d=size(mode);z=np.zeros((len(R),6,d,d),np.float32)
    yy,xx=np.ogrid[:d,:d];collisions=0;count=0
    for r in R:
        i=r['idx']
        t=z[i];a,b=coords(i,mode)
        x,y=a[:2];u,v=x+r['w']*b[0],y+r['h']*b[1]
        t[5]=((xx+.5>=x)&(xx+.5<u)&(yy+.5>=y)&(yy+.5<v))
        for g in r['gt']:
            x,y,u,v=np.array(g['box'])*b+a
            cx,cy=(x+u)/2,(y+v)/2;X,Y=int(cx),int(cy)
            if t[0,Y,X]==1:collisions+=1
            count+=1
            sig=max(.6,min(u-x,v-y)/6)
            t[0]=np.maximum(t[0],np.exp(-((xx-X)**2+(yy-Y)**2)/(2*sig**2)))
            t[1:5,Y,X]=[cx-X,cy-Y,np.log(u-x),np.log(v-y)]
            t[5,Y,X]=1.
    print('positive locations',mode,count,'collisions',collisions)
    return torch.tensor(z,device='cuda')
def fitdet(f,y,ids,seed,lr,init=None,part='all',steps=None):
    x,lookup=f;torch.manual_seed(seed);m=center_head()
    if init is not None:
        m.load_state_dict(init)
        if part=='last':
            for module in list(m.children())[:-1]:module.requires_grad_(False)
    steps=steps or cfg['steps']
    opt=torch.optim.AdamW(m.parameters(),lr=lr,weight_decay=.01,fused=True)
    order=np.random.default_rng(seed).choice(ids,(steps,min(cfg['batch'],len(ids))))
    assert all(lookup[i]==i for i in ids)
    loss_track=[]
    for step,j in enumerate(torch.tensor(order,device='cuda').unbind()):
        opt.zero_grad(set_to_none=True)
        b=x.index_select(0,j).float().contiguous(memory_format=torch.channels_last)
        z=m(b)
        t=y.index_select(0,j);v=t[:,5]
        h=t[:,0];pos=(h==1).float()
        logits=z[:,0];p=logits.sigmoid()
        focal=(F.softplus(-logits)*(1-p).square()*pos+F.softplus(logits)*p.square()*(1-h).pow(4))*v
        reg=F.smooth_l1_loss(z[:,1:],t[:,1:5],reduction='none',beta=.1)
        loss=(focal.sum()+(reg*pos[:,None]).sum())/pos.sum().clamp(min=1)
        loss.backward()
        torch.nn.utils.clip_grad_norm_(m.parameters(),10.)
        opt.step()
        if step in [0,steps//2,steps-1]:loss_track.append(loss.detach())
    m.track=torch.stack(loss_track).cpu().tolist()
    if not np.isfinite(m.track).all():raise ValueError('nonfinite loss')
    return m.eval()
@torch.no_grad()
def predict(m,f,ids,mode):
    x,lookup=f;d=size(mode);pred={}
    for k in range(0,len(ids),24):
        ind=ids[k:k+24]
        y=m(x[[lookup[i] for i in ind]].float().contiguous(memory_format=torch.channels_last))
        # Mask padding from the field transform ONLY (no access to truth).
        limits=np.array([np.array(R[i]['448' if mode=='up' else str(mode)])*(2 if mode=='up' else 1)/14 for i in ind])
        xx=np.arange(d)+.5
        valid=np.array([((xx>=l)&(xx<l+w))[None,:]&((xx>=t)&(xx<t+h))[:,None] for l,t,w,h in limits])
        heat=y[:,0].sigmoid()*torch.tensor(valid,device='cuda')
        heat=heat*(F.max_pool2d(heat,3,stride=1,padding=1)==heat)
        sc,ix=heat.flatten(1).topk(cfg['decode'])
        a=y[:,1:].flatten(2).gather(2,ix[:,None].expand(-1,4,-1))
        cx=ix%d+a[:,0];cy=ix//d+a[:,1];w,h=(.5*a[:,2:].clamp(-3,5).exp()).unbind(1)
        out=torch.stack([cx-w,cy-h,cx+w,cy+h,sc],2).cpu()
        for i,p in zip(ind,out):
            r=R[i];a,b=coords(i,mode)
            p[:,:4]=(p[:,:4]-torch.tensor(a,dtype=torch.float32))/torch.tensor(b,dtype=torch.float32)
            p[:,[0,2]]=p[:,[0,2]].clamp(0,r['w']);p[:,[1,3]]=p[:,[1,3]].clamp(0,r['h'])
            p=p[(p[:,4]>0)&(p[:,2]>p[:,0])&(p[:,3]>p[:,1])]
            pred[i]=p[nms(p[:,:4],p[:,4],cfg['nms'])].numpy()
    return pred
def limit_boxes(pred,k=100):
    return {i:v[:k] for i,v in pred.items()}
