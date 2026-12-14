"""Publisher-specific checkpoints, native positional interpolation and common token grids."""
from .common import *
import torch
from safetensors.torch import load_file

def use_fp32():
    torch.set_num_threads(1)
    torch.backends.cudnn.allow_tf32=False
    torch.backends.cuda.matmul.allow_tf32=False
    torch.set_float32_matmul_precision('highest')

class Frozen:
    def __init__(self,name):
        use_fp32()
        self.name=name
        ref=MODELS[name];file=ref['path']
        self.patch=ref['patch'];self.width=ref['width']
        assert digest(file)==ref['sha256'],file
        family,size=name.split('-')
        sz={'S':'small','B':'base'}[size]
        self.prefix=ref.get('prefix_tokens',1)
        if family=='DinoBloom':
            from dinov2.hub.backbones import dinov2_vits14,dinov2_vitb14
            m=(dinov2_vits14 if size=='S' else dinov2_vitb14)(pretrained=False,img_size=224)
        elif family=='DINOv2':
            from transformers import Dinov2Config,Dinov2Model
            cfg=Dinov2Config.from_json_file(str(Path(file).with_name('config.json')))
            m=Dinov2Model(cfg)
        else:
            import timm
            if family=='RedDino':
                m=timm.create_model(f'vit_{sz}_patch14_dinov2',pretrained=False,img_size=224,num_classes=0,dynamic_img_size=True)
            else:
                assert family=='DINOv3'
                m=timm.create_model(f'vit_{sz}_patch16_dinov3_qkvb',pretrained=False,num_classes=0)
        params=load_file(file) if file.endswith('safetensors') else torch.load(file,weights_only=True,map_location='cpu')
        rep=m.load_state_dict(params,strict=True)
        self.m=m.eval().requires_grad_(False).cuda()
        self.norm=m.layernorm if family=='DINOv2' else m.norm
        blocks=m.encoder.layer if family=='DINOv2' else m.blocks
        assert len(blocks)==12
        self.outputs={}
        def capture(i):
            def hook(mod,args,y):
                if i in self.layers:self.outputs[i]=y[0] if isinstance(y,tuple) else y
            return hook
        for i in (6,9,10,11,12):blocks[i-1].register_forward_hook(capture(i))
        self.mean=torch.tensor(C['norm_mean'],device='cuda')
        self.std=torch.tensor(C['norm_std'],device='cuda')
        self.params=sum(p.numel() for p in m.parameters())
        log(name,rep,self.params)
    @torch.no_grad()
    def forward(self,images,layers=(12,),bounds=None,check=False):
        x=torch.as_tensor(images,device='cuda')
        b,n,w,c=x.shape
        assert c==3 and n==w and n%self.patch==0
        g=n//self.patch
        x=(x.float()/255-self.mean)/self.std
        if bounds is not None:
            a,bw,t,l=torch.as_tensor(bounds,device=x.device)[:,:,None,None].unbind(1)
            v=torch.arange(n,device=x.device)
            valid=((v[:,None]>=t)&(v[:,None]<t+a)&(v>=l)&(v<l+bw))
            x.masked_fill_(~valid[:,:,:,None],0)
        self.layers=layers
        self.outputs.clear()
        run=self.m.forward_features if self.name.startswith('DINOv3') else self.m
        result=run(x.permute(0,3,1,2).contiguous())
        raw,out={},{}
        for k in layers:
            y=self.outputs[k];z=self.norm(y)
            assert z.shape==(len(x),g*g+self.prefix,self.width) and z.dtype==torch.float32
            raw[k]=y[:,self.prefix:]
            out[k]=z[:,self.prefix:].reshape(len(x),g,g,self.width)
            if check:
                assert not self.m.training and all(not p.requires_grad for p in self.m.parameters())
                assert torch.isfinite(z).all()
                if k==12:
                    if self.name.startswith('DINOv2'):
                        torch.testing.assert_close(z,result.last_hidden_state)
                    elif self.name.startswith('DINOv3'):torch.testing.assert_close(z,result)
                    else:torch.testing.assert_close(z[:,0],result,atol=1e-5,rtol=1e-5)
        self.outputs.clear()
        return out,raw
