"""Unmodified published encoders. Hooks capture block states or the final classifier input."""
from transfer.common import *
import torch
from safetensors.torch import load_file

class Encoder:
    def __init__(self,name):
        self.name=name
        ids={'bloom':0,'red':2,'dino':4,'conv':6,'eff':7}
        lines=(PRE/'vit-sha256.txt').read_text().splitlines()+(PRE/'cnn-sha256.txt').read_text().splitlines()
        digest,p=lines[ids[name]].split(None,1)
        self.digest=digest
        assert sha(p)==digest
        if name=='bloom':
            from dinov2.hub.backbones import dinov2_vits14
            m=dinov2_vits14(pretrained=False,img_size=224)
        elif name=='red':
            import timm
            m=timm.create_model('vit_small_patch14_dinov2',pretrained=False,img_size=224,num_classes=0)
        elif name=='dino':
            from transformers import Dinov2Config,Dinov2Model
            cfg=Dinov2Config.from_json_file(str(Path(p).with_name('config.json')))
            m=Dinov2Model(cfg)
        else:
            from torchvision.models import efficientnet_b0,convnext_tiny
            m=(convnext_tiny if name=='conv' else efficientnet_b0)(weights=None)
        state=load_file(p) if p.endswith('safetensors') else torch.load(p,weights_only=True,map_location='cpu')
        report=m.load_state_dict(state,strict=True)
        self.m=m.eval().requires_grad_(False).cuda()
        assert all(not t.training for t in m.modules()) and not any(t.requires_grad for t in m.parameters())
        self.params=sum(t.numel() for t in m.parameters())
        print('strict',name,digest,report,'params',self.params,'trainable',0,'device',torch.cuda.get_device_name(0))
        self.layers={}
        if name in VIT:
            self.norm=m.layernorm if name=='dino' else m.norm
            blocks=m.encoder.layer if name=='dino' else m.blocks
            assert len(blocks)==12
            for i in C['vit_layers']:
                blocks[i-1].register_forward_hook(self.capture(i))
        else:
            self.head=m.classifier[-1]
            self.head.register_forward_pre_hook(self.prehead)
        self.mean=torch.tensor(C['mean'],device='cuda')[None,:,None,None]
        self.std=torch.tensor(C['std'],device='cuda')[None,:,None,None]

    def capture(self,i):
        def hook(_,args,out):
            self.layers[i]=out[0] if isinstance(out,tuple) else out
        return hook

    def prehead(self,_,args):
        self.layers[0]=args[0]

    def forward(self,x,regions=None,check=False,spatial=False):
        proc=torch.as_tensor(x,device='cuda').permute(0,3,1,2).contiguous().float()/255.
        proc=(proc-self.mean)/self.std
        self.layers.clear()
        y=self.m(proc)
        if self.name not in VIT:
            feats=self.layers[0]
            if check:torch.testing.assert_close(self.head(feats),y,rtol=0,atol=1e-5)
            return feats
        if regions is not None:
            weights=torch.as_tensor(regions[:,:2],device='cuda')
            weights=weights/weights.sum(-1,keepdim=True)
        pooled=[]
        for i in C['vit_layers']:
            hn=self.norm(self.layers[i])
            cls,patch=hn[:,0],hn[:,1:]
            assert hn.shape[1:]==(257,384)
            pair=[cls,patch.mean(dim=1)]
            if regions is not None:
                pair+=list(torch.bmm(weights,patch).unbind(1))
            pooled.append(torch.stack(pair,1))
        if check:
            ref=y.last_hidden_state[:,0] if self.name=='dino' else y
            self.checkerr=float((ref-cls).abs().max())
            torch.testing.assert_close(cls,ref,rtol=1e-5,atol=1e-5)
        if spatial:
            return patch,self.layers[12][:,1:].norm(dim=-1)
        return torch.stack(pooled,1)

