from dense_probe.scoring import *
from dense_probe.linear import *
from dense_probe.backbone import use_fp32
use_fp32()
save_meta()
torch.manual_seed(11)
rng=np.random.default_rng(42)
def reference(y,p,k):
    out=[]
    def inner(a):
        m=np.pad(np.where(y==255,255,a),1,constant_values=255)
        u=(m!=255)&(m!=i)
        return (a==i)&(y!=255)&(u[:-2,1:-1]|u[2:,1:-1]|u[1:-1,:-2]|u[1:-1,2:])
    for i in range(1,k+1):
        ep,ey=inner(p),inner(y)
        v=[((p==i)&(y==i)).sum(),((p==i)&(y!=255)).sum(),(y==i).sum(),ep.sum(),ey.sum()]
        for r in (2,4):
            q=np.arange(-r,r+1)
            disk=(q**2+q[:,None]**2<=r*r).astype('u1')
            v.extend([(a&cv2.dilate(b.astype('u1'),disk)).sum() for a,b in [(ep,ey),(ey,ep)]])
        out.append(v)
    return np.array(out)
passed=0
for k,c,g,patch in [(1,2,36,14),(1,3,32,16),(2,3,32,14),(5,6,32,16),(6,7,36,16)]:
    ys=[rng.integers(k+1,size=s,dtype=np.uint8) for s in [(128,190),(61,33),(76,76)]]
    for y in ys:y[10:30,:]=255
    z=torch.randn(len(ys),c,g,g,device='cuda')
    y,m,mx=pack(ys,g*patch)
    out,p=native(z,torch.tensor(y,device='cuda'),torch.tensor(m,device='cuda'),mx,patch,k,True,True)
    for j,gt in enumerate(ys):
        off,h,w,a,d,t,l=m[j]
        xx,yy=np.meshgrid((np.arange(w)+.5)*d/w+l,(np.arange(h)+.5)*a/h+t)
        coords=np.stack([xx,yy],-1)*2/(g*patch)-1.
        up=F.grid_sample(z[j:j+1].cpu().double(),torch.tensor(coords)[None],padding_mode='border',align_corners=False)[0]
        if c==3 and k==1:up=torch.stack((up[0],torch.logsumexp(up[1:],dim=0)))
        pp=p[off:off+h*w].view(h,w).cpu().numpy()
        assert (pp[gt==255]==255).all()
        near=np.abs(np.diff(np.sort(up.numpy(),axis=0)[-2:],axis=0)[0])<3e-5
        assert not ((up.argmax(0).numpy()!=pp)&(gt!=255)&~near).any()
        np.testing.assert_array_equal(reference(gt,pp,k),out[j].cpu().numpy())
        passed+=1
log('native checks',passed)
for ds,ch,g,patch in [('wb',384,32,14),('wb6',768,32,16),('wb',3072,32,16),('bm6',768,36,16)]:
    m=head(ch,ds,'last',17)
    opt=optimizer(m,.001)
    x=torch.randn(16,ch,g,g,device='cuda')
    y=torch.randint(len(C['classes'][ds])+1,(16,g*patch,g*patch),device='cuda',dtype=torch.uint8)
    for i in range(56):
        if i==6:
            torch.cuda.synchronize();start=time.time()
        opt.zero_grad(set_to_none=True)
        ce=loss(m(x),y);ce.backward();opt.step()
    torch.cuda.synchronize()
    log(ds,ch,'msec per step',(time.time()-start)*20,ce.item())
    assert torch.isfinite(ce)
write(OUT/'metrics.json',{'overall':{'checks':passed}})
