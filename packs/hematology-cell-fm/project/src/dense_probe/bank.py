"""One model, one release and one split in RAM. Training and query splits never share a bank."""
from .common import *
from concurrent.futures import ThreadPoolExecutor
import torch

class Banks:
    def __init__(self,net,images,ids,layers,diagnose=None):
        self.ids=ids
        self.images=images
        self.patch=net.patch
        self.width=net.width
        self.indices={i:t for t,i in enumerate(ids)}
        self.g=g=grid(images.ds); n=g*net.patch
        self.n=n
        self.x={k:torch.empty(len(ids),g,g,net.width) for k in layers}
        def load(i):
            r=images.rows[i]
            return resize(images.get(i),n),dims(r['h'],r['w'],n)
        batch=24
        start=time.time()
        with ThreadPoolExecutor(10) as pool:
            def queue(t):return [pool.submit(load,i) for i in ids[t:t+batch]]
            future=queue(0)
            for t in range(0,len(ids),batch):
                x,bounds=zip(*(f.result() for f in future))
                future=queue(t+batch)
                out,raw=net.forward(np.stack(x),layers,bounds,check=(t==0))
                if diagnose:diagnose(ids[t:t+len(x)],out,raw,bounds)
                for k,z in out.items():
                    self.x[k][t:t+len(x)].copy_(z)
                del out,raw
                if t and t%(batch*100)==0:log(net.name,images.ds,'extracted',t,len(ids))
        log(net.name,images.ds,len(ids),layers,'extract sec',round(time.time()-start,1))
    def masks(self,ds,ids=None):
        ids=self.ids if ids is None else ids
        def load(i):return resize(label(self.images.get(i,True),ds),self.n,True)
        y=np.empty((len(ids),self.n,self.n),'u1')
        with ThreadPoolExecutor(8) as pool:
            for a in range(0,len(ids),100):
                for j,yy in enumerate(pool.map(load,ids[a:a+100])):
                    y[a+j]=yy
        assert y.max()<=len(C['classes'][ds]) or np.all((y==255)|(y<=len(C['classes'][ds])))
        count=(self.n**2-(y==255).sum(axis=(1,2))).astype('i')
        assert count.min()>0
        return torch.from_numpy(y).cuda(),torch.from_numpy(count).cuda()
    def take(self,layers,index):
        x=[self.x[k][index].cuda() for k in layers]
        return (torch.cat(x,dim=-1) if len(x)>1 else x[0]).permute(0,3,1,2).contiguous()

class Batches:
    """Resident training batches where possible. Stream stacked features in a bounded ring."""
    def __init__(self,bank,layers):
        self.bank=bank
        self.layers=layers
        self.n=len(bank.ids)
        self.ch=bank.width*len(layers)
        self.resident=None
        self.b=C['batch']
        numel=bank.g**2*self.n*self.ch
        if numel*4<19.6e9:
            try:
                self.resident=torch.empty(self.n,self.ch,bank.g,bank.g,device='cuda')
                for i in range(0,self.n,32):
                    self.resident[i:i+32].copy_(bank.take(layers,slice(i,i+32)))
            except torch.cuda.OutOfMemoryError:
                self.resident=None
                torch.cuda.empty_cache()
        if self.resident is None:
            shape=(len(layers),self.b,bank.g,bank.g,bank.width)
            self.host=[torch.empty(shape,pin_memory=True) for _ in range(2)]
            self.done=[torch.cuda.Event() for _ in range(2)]
            self.t=0
        log('train cache',self.n,self.ch,'gpu' if self.resident is not None else 'stream')
    def sample(self,idx,idx_gpu):
        if self.resident is not None:return self.resident.index_select(0,idx_gpu)
        slot=self.t%2
        buf=self.host[slot]
        if self.t>=2:self.done[slot].synchronize()
        self.t+=1
        for j,k in enumerate(self.layers):
            torch.index_select(self.bank.x[k],0,idx,out=buf[j])
        x=buf.cuda(non_blocking=True)
        self.done[slot].record()
        return x.permute(1,0,4,2,3).reshape(self.b,self.ch,self.bank.g,self.bank.g).contiguous()

def support_ids(images,ds):
    by=defaultdict(list)
    for i in images.ids('train'):
        r=images.rows[i]
        if ds=='wb' or ds=='krd':
            labels=np.unique(label(images.get(i,True),ds)) if ds=='wb' and '1' not in r['counts'] else list(map(int,r['counts']))
        else:labels=list(map(int,r['counts']))
        if all(k in labels for k in range(1,len(C['classes'][ds])+1)):
            by[r['group']].append(i)
    sets={}
    for seed in C['support_seeds']:
        groups=sorted(by,key=lambda g:key((ds,seed,g)))[:5]
        assert len(groups)==5
        sets[seed]=[min(by[g],key=lambda i:key((ds,seed,images.rows[i]['name']))) for g in groups]
    return sets,dict(eligible_groups=len(by),eligible_images=sum(map(len,by.values())),groups_used=len({images.rows[i]['group'] for sel in sets.values() for i in sel}))

@torch.no_grad()
def predict(bank,heads,layers,shifts=None):
    sums=None
    result={key:[] for key in heads}
    for i in range(0,len(bank.ids),32):
        x=bank.take(layers,slice(i,i+32))
        for key,h in heads.items():
            assert not h.training
            result[key].append(h(x))
        if shifts is not None:
            # All tokens that passed through the head, including padding, as in source BN.
            if sums is None:sums=[torch.zeros(x.size(1),device='cuda') for _ in range(2)]
            sums[0]+=x.sum((0,2,3));sums[1]+=x.square().sum((0,2,3))
        del x
    if shifts is not None:
        tot=len(bank.ids)*bank.g**2
        mean=sums[0]/tot;var=(sums[1]/tot-mean.square()).clamp_min(0)
        for key,h in heads.items():
            bn=h[1];den=(bn.running_var+bn.eps)
            shifts[key]=dict(mean_z_rms=float(((mean-bn.running_mean).square()/den).mean().sqrt()),
                             log_var_rms=float(((var+bn.eps)/den).log().square().mean().sqrt()))
    return {key:torch.cat(v) for key,v in result.items()}
