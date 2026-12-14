from dense_transfer.study import *
from dense_transfer.geometry import *
from functools import lru_cache
import concurrent.futures as cf
import torch
import torch.nn.functional as F
from torch import nn
pool=cf.ThreadPoolExecutor(10)
cfg=H['seg']
cols=['dice','iou','boundary_1','boundary_2','boundary_5','area_bias','failure']
@lru_cache(maxsize=3000)
def original(c):
    r,g=cells[c];w,h=r['w'],r['h']
    # Include the full union of target polygon and input window, also in shifted evaluations.
    x,y,d=g['win']
    xy=np.concatenate([np.array(a).reshape(-1,2) for a in g['poly']])
    left,top=np.floor(xy.min(0)).astype(int);right,bottom=np.ceil(xy.max(0)).astype(int)+1
    ox,oy=min(x,left),min(y,top)
    side=max(x+d-ox,y+d-oy,right-ox,bottom-oy)
    m,_=mapmask([ox,oy,side],g['poly'],w,h)
    return (ox,oy,side),m
def score(c,pred,win=None,detail=True):
    r,g=cells[c]
    (x,y,d),a=original(c)
    u,v,l=win or g['win']
    if pred is None:
        yy,xx=np.ogrid[:l,:l];i,j,k,m=g['box']
        pred=(((xx+u+.5-(i+k)/2)/((k-i)*.5))**2+((yy+v+.5-(j+m)/2)/((m-j)*.5))**2<=1).astype('uint8')
    else:pred=cv2.resize(pred.astype('uint8'),(l,l),interpolation=cv2.INTER_NEAREST_EXACT)
    b=np.zeros_like(a)
    left=max(0,u);top=max(0,v);right=min(u+l,r['w']);bottom=min(v+l,r['h'])
    if win is None:
        b[top-y:bottom-y,left-x:right-x]=pred[top-v:bottom-v,left-u:right-u]
        na,nb,ab=map(cv2.countNonZero,(a,b,a&b))
    else:
        nb=cv2.countNonZero(pred[top-v:bottom-v,left-u:right-u]);na=cv2.countNonZero(a)
        i,j,k,m=max(x,left),max(y,top),min(x+d,right),min(y+d,bottom)
        ab=cv2.countNonZero(a[j-y:m-y,i-x:k-x]&pred[j-v:m-v,i-u:k-u]) if k>i and m>j else 0
    dice=2*ab/(na+nb)
    if not detail:return dice
    assert win is None
    def contour(z):return z-cv2.erode(z,np.ones((3,3),np.uint8),borderType=cv2.BORDER_CONSTANT,borderValue=0)
    ca,cb=contour(a),contour(b)
    def dist(a,b):return cv2.distanceTransform(1-a,cv2.DIST_L2,cv2.DIST_MASK_PRECISE)[b>0]
    bf=[0.]*3
    if nb>0:
        da,db=dist(ca,cb),dist(cb,ca)
        for j,p in enumerate([.01,.02,.05]):
            tol=max(1,2*np.sqrt(na/np.pi)*p)
            pr,rc=np.mean(da<=tol),np.mean(db<=tol)
            bf[j]=2*pr*rc/max(1e-12,pr+rc)
    return [dice,ab/(na+nb-ab),*bf,nb/na-1,int(dice<cfg['failure_below'])]
def scores(ids,masks=None,detail=True):
    return np.array(list(pool.map(lambda i:score(ids[i],None if masks is None else masks[i],detail=detail),range(len(ids)))))
def loadseg():
    x=np.load(ROOT/'cells.npy')
    return torch.tensor(np.where(x[:,:,:,4]>0,x[:,:,:,3].astype('int16'),-100),device='cuda',dtype=torch.long)
def tokens(name,l):
    return torch.from_numpy(np.load(ROOT/f'{name}-cell-{l}.npy')).cuda().float()
def net():
    return nn.Sequential(nn.BatchNorm2d(384),nn.Conv2d(384,2,1)).cuda()
def up(z):
    return F.interpolate(z,size=224,mode='bilinear',align_corners=False)
def fitseg(x,y,ids,seed,lr,from_model=None,part='all',steps=None):
    torch.manual_seed(seed)
    m=net()
    if from_model is not None:
        m.load_state_dict(from_model)
        m.eval()
        if part=='last':m[0].requires_grad_(False)
    steps=steps or cfg['steps']
    opt=torch.optim.AdamW(m.parameters(),lr=lr,weight_decay=0)
    idx=torch.tensor(np.random.default_rng(seed).choice(ids,(steps,min(cfg['batch'],len(ids)))),device='cuda')
    for j in idx.unbind():
        opt.zero_grad(set_to_none=True)
        loss=F.cross_entropy(up(m(x.index_select(0,j))),y.index_select(0,j),ignore_index=-100)
        loss.backward();opt.step()
    if not torch.isfinite(loss):raise ValueError('invalid segmentation loss')
    return m.eval()
@torch.no_grad()
def logits(m,x,ids):
    return torch.cat([m(x[ids[i:i+128]]) for i in range(0,len(ids),128)])
@torch.no_grad()
def hard(z,t=0):
    return np.concatenate([((a[:,1]-a[:,0])>t).byte().cpu().numpy() for a in map(up,z.split(128))])
@torch.no_grad()
def dev(z,y,ids,thresholds=(0,)):
    w=torch.as_tensor(macro(ids).mean(0),device='cuda',dtype=torch.float32)
    z=up(z);q=z[:,1]-z[:,0]
    truth=y[ids];a=truth>0;v=truth!=-100
    def evaluate(t):
        b=(q>t)&v
        return w@(2*(a&b).sum((1,2))/(a.sum((1,2))+b.sum((1,2))).clamp(min=1))
    vals=torch.stack([evaluate(t) for t in thresholds]).cpu().numpy()
    return float(np.max(vals)),thresholds[int(np.argmax(vals))]
def report_slices(result,ids,**params):
    rows=[]
    for label,j in sliced(ids):
        w=macro([ids[i] for i in j])
        rows.append(dict(**params,subset=label,units=len(w),cells=len(j),**dict(zip(cols,(w@result[j]).mean(0)))))
    return rows
