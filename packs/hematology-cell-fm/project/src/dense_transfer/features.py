from dense_transfer.common import *
import torch
from safetensors.torch import load_file

class FeatureGrid:
    """Published architecture with native positional interpolation. Frozen throughout."""
    def __init__(self,name):
        self.name=name
        ref=Path('scratch/transfer-plan/prep/vit-sha256.txt').read_text().splitlines()
        sha,file=ref[{'bloom':0,'red':2,'dino':4}[name]].split(None,1)
        assert digest(file)==sha
        if name=='bloom':
            from dinov2.hub.backbones import dinov2_vits14
            m=dinov2_vits14(pretrained=False,img_size=224)
        elif name=='red':
            import timm
            m=timm.create_model('vit_small_patch14_dinov2',pretrained=False,img_size=224,num_classes=0,dynamic_img_size=True)
        else:
            from transformers import Dinov2Config,Dinov2Model
            cfg=Dinov2Config.from_json_file(str(Path(file).with_name('config.json')))
            m=Dinov2Model(cfg)
        state=load_file(file) if file.endswith('safetensors') else torch.load(file,weights_only=True,map_location='cpu')
        report=m.load_state_dict(state,strict=True)
        self.m=m.eval().requires_grad_(False).cuda()
        self.norm=m.layernorm if name=='dino' else m.norm
        self.outputs={}
        def hook(k):
            def save_state(mod,arg,out):
                if k in self.requested:self.outputs[k]=out[0] if isinstance(out,tuple) else out
            return save_state
        blocks=m.encoder.layer if name=='dino' else m.blocks
        assert len(blocks)==12
        for k in C['layers']:blocks[k-1].register_forward_hook(hook(k))
        self.mean=torch.tensor([.485,.456,.406],device='cuda')[None,:,None,None]
        self.std=torch.tensor([.229,.224,.225],device='cuda')[None,:,None,None]
        print(name,sha,report,sum(p.numel() for p in m.parameters()),flush=True)

    @torch.no_grad()
    def __call__(self,images,layers=(12,),check=False):
        x=torch.as_tensor(images,device='cuda').permute(0,3,1,2).contiguous().float()/255
        x=(x-self.mean)/self.std
        self.outputs.clear(); self.requested=layers
        b,c,h,w=x.shape
        assert h%14==w%14==0
        y=self.m(x)
        out={}
        for k in layers:
            z=self.norm(self.outputs[k])
            assert z.shape==(b,h//14*(w//14)+1,384)
            out[k]=z[:,1:].transpose(1,2).reshape(b,384,h//14,w//14).contiguous()
        if check:
            r=y.last_hidden_state[:,0] if self.name=='dino' else y
            torch.testing.assert_close(z[:,0],r,atol=1e-5,rtol=1e-5)
            assert torch.isfinite(z).all()
            if self.name=='red' and h==224:
                import timm
                m=timm.create_model('vit_small_patch14_dinov2',pretrained=False,img_size=224,num_classes=0)
                m.load_state_dict(self.m.state_dict(),strict=True)
                v=m.cuda().eval().forward_features(x)
                torch.testing.assert_close(v,z,atol=1e-5,rtol=1e-5)
                print('RedDino original vs dynamic 224 all tokens max error',float((v-z).abs().max()))
        return out
