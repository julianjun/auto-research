"""Frozen readouts and a patient-only training loop. All logits are per-patient."""
from bloom_audit.base import *
import torch
from torch import nn
from torch.nn import functional as F
from copy import deepcopy
torch.set_num_threads(1)
primary=['cls-att','patch-att','cls-mean','patch-mean']
variants=primary+['join-att','copy-att','shuffle-att','midcls-att','midpatch-att']
def perm(n,s):
    p=np.random.default_rng(s).permutation(n)
    a=np.empty(n,int);a[p]=np.roll(p,1)
    assert np.all(a!=np.arange(n))
    return a
def dataset(name,train=False,keys=('clean','mid')):
    stage='source' if train else 'mil'
    m=load(stage+'.json');pat=m['pat']
    if not train:
        old=load('source.json')
        assert m['rows'][:len(old['rows'])]==old['rows'] and m['pat'][:82]==old['pat']
    data={}
    for st in ['source'] if train else ['source','mil']:
        with np.load(W/f'{st}-{name}.npz') as f:
            assert f['manifest']==sha(W/(st+'.json'))
            for k in keys:
                a=f[k]
                if k not in data:data[k]=np.full((len(m['rows']),*a.shape[1:]),np.nan,np.float32)
                data[k][f['idx']]=a
    return m,{k:torch.from_numpy(x) for k,x in data.items()}
def indices(m):
    return np.array(m['bags']),np.array([p['y'] for p in m['pat']]),np.array([p['fold'] for p in m['pat']])
class Head(nn.Module):
    def __init__(self,var):
        super().__init__()
        self.read,self.pool=var.split('-')
        self.joint=self.read in ('join','copy','shuffle')
        self.fc=nn.Linear(768 if self.joint else 384,C['hidden'])
        self.pred=nn.Linear(C['hidden'],1)
        if self.pool=='att':
            self.att=nn.Sequential(nn.Linear(C['hidden'],C['attention']),nn.Tanh(),nn.Linear(C['attention'],1))
        self.register_buffer('mu',torch.zeros(2,384))
        self.register_buffer('sd',torch.ones(2,384))
    def standardize(self,x):
        return (x-self.mu)/self.sd
    def select(self,x,order=None):
        if self.joint:
            c,p=x.unbind(-2)
            if self.read=='copy':p=c
            if self.read=='shuffle':p=p[order]
            return torch.cat([F.normalize(t,dim=-1)*np.sqrt(384) for t in [c,p]],-1)
        return x[...,int('patch' in self.read),:]
    def components(self,x):
        h=F.relu(self.fc(x))
        v=self.pred(h).squeeze(-1)
        w=self.att(h).squeeze(-1) if self.pool=='att' else torch.zeros_like(v)
        return v,w
    def forward(self,x):
        v,w=self.components(x)
        return (w.softmax(-1)*v).sum(-1)
    def predict(self,x,order=None):
        return self(self.select(self.standardize(x),order)).sigmoid()
def head(name,var,s,f):
    h=Head(var)
    h.load_state_dict(torch.load(W/'heads'/f'{name}-{var}-{s}-{f}.pt',map_location='cpu',weights_only=True))
    return h.eval()
def train_heads(name,m,data,s,f):
    bags,y,fold=indices(m);Y=torch.FloatTensor(y)
    tr=np.flatnonzero(fold!=f);dv=np.flatnonzero(fold==f)
    assert len(y)==82 and set(np.unique(y[dv]))=={0,1}
    valid=bags[dv];pat=m['pat']
    ix=np.concatenate([pat[i]['idx'] for i in tr])
    rng=np.random.default_rng(s+f*1000)
    picks=np.array([[rng.choice(pat[i]['idx'],C['bag'],replace=False) for i in tr] for e in range(C['epochs'])])
    orders=[rng.permutation(len(tr)) for _ in picks]
    result=[]
    for var in variants:
        torch.manual_seed(s+f*1000)
        x=data['mid' if 'mid' in var else 'clean']
        h=Head(var)
        h.mu.copy_(x[ix].mean(0));h.sd.copy_(x[ix].std(0,unbiased=False).clamp_min(1e-6))
        x=h.standardize(x)
        dev=h.select(x[valid],perm(len(dv),s+f+1234))
        opt=torch.optim.AdamW(h.parameters(),lr=C['lr'],weight_decay=C['decay'])
        best=np.inf;path=[];best_epoch=-1
        for epoch,(pick,order) in enumerate(zip(picks,orders)):
            h.train()
            X=h.select(x[pick],perm(len(tr),s+f+epoch*43))
            for j in range(0,len(order),C['batch']):
                u=order[j:j+C['batch']]
                logit=h(X[u]);loss=F.binary_cross_entropy_with_logits(logit,Y[tr[u]])
                opt.zero_grad(set_to_none=True)
                loss.backward();opt.step()
            h.eval()
            with torch.no_grad():
                score=float((h(dev).sigmoid()-Y[dv,None]).square().mean())
            assert np.isfinite(score)
            path.append(score)
            if score<best:
                best=score;best_epoch=epoch;state=deepcopy(h.state_dict())
            if epoch-best_epoch>=C['patience']:break
        torch.save(state,W/'heads'/f'{name}-{var}-{s}-{f}.pt')
        result.append(dict(model=name,variant=var,seed=s,fold=f,epoch=best_epoch+1,epochs=len(path),brier=best,curve=json.dumps(path)))
    return result
