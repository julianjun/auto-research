"""Local diagnostics for the publisher's MGG pairs. No ROI supplied to the classifier."""
from bloom_audit.cells import *
kernel=np.ones((5,5),np.uint8)
yy,xx=np.indices((360,360))
rad=np.hypot(xx-179.5,yy-179.5)
def inner(y,v):
    return cv2.erode((y==v).astype('uint8'),kernel).astype(bool)
def anchors(x,y):
    masks=[inner(y,j) for j in (0,2,4,1)]
    if min(i.sum() for i in masks)<64:return None
    a,b,c,d=[np.median(x[i],axis=0) for i in masks]
    od=np.log((a+1)/(np.stack([b,c])+1))
    if np.linalg.norm(od,axis=1).min()<.01:return None
    lab=cv2.cvtColor(np.float32([[d]])/255,cv2.COLOR_RGB2LAB)[0,0]
    return dict(white=a.tolist(),od=od.tolist(),ab=lab[1:].tolist())
def scale_info(x,y):
    w=np.isin(y,[1,2,5])
    if not w.any():return {}
    count,mask,stats,cent=cv2.connectedComponentsWithStats((y==4).astype('uint8'))
    valid=[];safe=[];borders=0;irregular=0
    for i,(u,v,a,b,area) in enumerate(stats[1:],1):
        if min(u,v,360-u-a,360-v-b)<2:
            borders+=1;continue
        roi=(mask[v:v+b,u:u+a]==i).astype('uint8')
        contour=max(cv2.findContours(roi,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)[0],key=cv2.contourArea)
        circ=4*np.pi*area/max(cv2.arcLength(contour,True),1)**2
        if min(a,b)<24 or max(a,b)>148 or min(a,b)/max(a,b)<.74 or circ<.72 or area/(a*b)<.61:
            irregular+=1;continue
        center=cent[i]
        d=2*np.sqrt(area/np.pi)
        valid.append((i,d,*center))
        margin=int(np.ceil(.07*max(a,b)))+3
        if min(u,v,360-u-a,360-v-b)<=margin:continue
        sub=np.s_[v-margin:v+b+margin,u-margin:u+a+margin]
        extended=cv2.dilate((mask[sub]==i).astype('uint8'),np.ones((2*margin+1,)*2,np.uint8))
        if not ((extended>0)&(mask[sub]!=i)&(y[sub]!=0)).any():safe.append(i)
    info=dict(n=len(valid),safe=safe,edge=borders,irregular=irregular,diam=2*np.sqrt(w.sum()/np.pi),offset=float(rad[w].mean()),focus=float(cv2.Laplacian(cv2.cvtColor(x,cv2.COLOR_RGB2GRAY),cv2.CV_32F)[w].var()))
    if valid:
        _,d,u,v=np.array(valid).T
        info.update(red=np.median(d),ratio=info['diam']/np.median(d),radius=np.median(np.hypot(u-179.5,v-179.5)))
    return info
def scaled(x,y,info,scale):
    count,mask,stats,cent=cv2.connectedComponentsWithStats((y==4).astype('uint8'))
    z=x.copy()
    for i in info['safe']:
        orig=(mask==i)
        M=cv2.getRotationMatrix2D(tuple(cent[i]),0,scale)
        alpha=cv2.warpAffine(orig.astype('float32'),M,(360,360))
        active=orig|(alpha>0)
        if (active&~orig&(y!=0)).any():return None
        if scale==1:continue
        ring=(cv2.dilate(orig.astype('uint8'),np.ones((9,9),np.uint8))>0)&(y==0)
        if ring.sum()<64:return None
        blank=np.median(x[ring],0)
        val=cv2.warpAffine(x*orig[:,:,None].astype('float32'),M,(360,360))
        z[active]=np.clip(np.rint(val[active]+blank*(1-alpha[active,None])),0,255)
    white=np.isin(y,[1,2,5])
    assert np.array_equal(x[white],z[white])
    return z
def blank_edit(x,y,size):
    idx=np.flatnonzero(inner(y,0))
    if len(idx)<size:return None
    # Use contiguous blank ranked by distance to the largest empty core.
    d=cv2.distanceTransform((y==0).astype('uint8'),cv2.DIST_L2,5)
    v,u=np.unravel_index(d.argmax(),d.shape)
    choose=idx[np.argsort(((xx-u)**2+(yy-v)**2).ravel()[idx])[:size]]
    z=x.copy();z.reshape(-1,3)[choose]=np.median(x.reshape(-1,3)[choose],0)
    return z
def od_edit(x,white,A,delta):
    # Two unconstrained empirical color directions with an untouched residual.
    od=np.log((np.array(white,np.float32)+1)/(x.astype(np.float32)+1))
    A=np.array(A,np.float32)
    weights=od@np.linalg.pinv(A)
    err=np.abs((weights@A+(od-weights@A))-od).max()
    step=(np.exp(delta)-1)*weights[:,:,:1]*A[0]
    z=(x.astype(np.float32)+1)*np.exp(-step)-1
    clipped=((z>255.0001)|(z<-.0001)).any(2).mean()
    return z.round().clip(0,255).astype('uint8'),float(clipped),float(err)
def scale_set(x,y,r):
    if len(r.get('safe',[]))<2:return {}
    edits={k:scaled(x,y,r,s) for k,s in [('small',.9),('large',1.1),('sham',1.)]}
    if any(v is None for v in edits.values()):return {}
    assert np.array_equal(x,edits['sham'])
    for k in ['small','large']:
        size=int((edits[k]!=x).any(2).sum())
        blank=blank_edit(x,y,size)
        if blank is None:return {}
        edits['blank_'+k]=blank
    for v in edits.values():assert np.array_equal(x[y!=4][(y[y!=4]!=0)],v[y!=4][(y[y!=4]!=0)])
    return edits
def stain_set(x,r,axes):
    if axes['angle']<15 or not r.get('anchors'):return {},{}
    edits={};audit={}
    for k,d in [('m',-.25),('p',.25),('pp',.5),('mm',-.5),('zero',0)]:
        z,clip,err=od_edit(x,r['anchors']['white'],axes['axes'],d*axes['iqr'])
        audit[k]=clip
        audit['err']=max(audit.get('err',0.),err)
        if clip<=.01:edits[k]=z
    assert np.array_equal(edits['zero'],x)
    return edits,audit
def local_set(x,y,r,axes):
    if r['label'] not in axes['ab'] or r['color'] not in ['blue','purple blue']:return {},{}
    # Equal supports within 20-pixel radial bins. Smooth weights remain inside eroded regions.
    pools=[inner(y,i) for i in (1,4,0)]
    masks=np.zeros((3,360,360),np.float32)
    for d in range(0,260,20):
        g=(rad>=d)&(rad<d+20)
        idx=[np.flatnonzero(z&g) for z in pools]
        k=min(map(len,idx))
        if k<8:continue
        for j,q in enumerate(idx):
            sel=q[np.linspace(0,len(q)-1,k).round().astype(int)]
            masks[j].flat[sel]=1
    size=masks[0].sum()
    audit=dict(area=int(size))
    if size<64:return {},audit
    ab=np.array(axes['ab'][r['label']]);ab/=np.linalg.norm(ab)
    lab=cv2.cvtColor(np.float32(x)/255,cv2.COLOR_RGB2LAB)
    dirs={'purple':np.r_[0,ab],'blue':np.r_[0,-ab],'orth':np.r_[0,ab[1],-ab[0]],'light':np.array([1.,0.,0.])}
    out={}
    for region,mask,inside in zip(['cyto','red','blank'],masks,pools):
        alpha=cv2.GaussianBlur(mask,(5,5),.9)*inside
        active=alpha>0
        # Restrict the transform to affected pixels. Match integrated Lab contrast within 15%.
        vals=lab[active].reshape(1,-1,3)
        w=alpha[active].reshape(1,-1,1)
        for k,d in dirs.items():
            a=4.*size/w.sum()
            for step in range(4):
                changed=vals+np.float32(w*a*d)
                pix=np.rint(255*cv2.cvtColor(changed,cv2.COLOR_LAB2RGB)).clip(0,255).astype('uint8')
                delta=np.linalg.norm(cv2.cvtColor(np.float32(pix)/255,cv2.COLOR_RGB2LAB)-vals,axis=2).sum()/size
                if abs(delta-4)<.25:break
                a*=4/max(delta,.1)
            if abs(delta-4)>.6:return {},dict(**audit,failed=region+'-'+k)
            z=x.copy();z[active]=pix.reshape(-1,3)
            out[region+'-'+k]=z
            audit[region+'-'+k]=float(delta)
    return out,audit
