from dense_probe.backbone import use_fp32
from dense_probe.linear import *
use_fp32()
save_meta()
torch.manual_seed(17)
data=[]
for c,g in [(2,36),(3,32),(6,32),(7,36)]:
    for p in [14,16]:
        z=(torch.randn(16,c,g,g,device='cuda')*3).requires_grad_()
        y=torch.randint(c,(16,g*p,g*p),dtype=torch.uint8,device='cuda')
        y[:,:,:109]=255
        y[3,101:182]=255
        den=(y!=255).sum(dtype=torch.int32)
        ref=loss(z,y)
        ref.backward()
        val,grad=bilinear_ce(z,y,den)
        dr=float((grad-z.grad).norm()/z.grad.norm())
        err=float((val-ref.detach()).abs())
        log(c,g,p,err,dr)
        assert dr<1e-4 and err<1e-5
        torch.cuda.synchronize();start=time.time()
        for _ in range(80):bilinear_ce(z,y,den)
        torch.cuda.synchronize()
        data.append(dict(c=c,g=g,p=p,ce_abs=err,grad_rel=dr,ms=(time.time()-start)*1000/80))
table(OUT/'errors.csv',data)
write(OUT/'metrics.json',{'overall':{'max_abs':max(x['ce_abs'] for x in data),'max_grad_rel':max(x['grad_rel'] for x in data)}})
