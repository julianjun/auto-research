from dense_transfer.common import *
import cv2,math
from PIL import Image
cv2.setNumThreads(1)

def window(box):
    x,y,u,v=box
    l=int(math.ceil(max(u-x,v-y)*C['box_margin_factor']))
    return [round((x+u-l)/2),round((y+v-l)/2),l]

def crop(image,win,target=224):
    x,y,d=win;h,w=image.shape[:2]
    l,t=max(x,0),max(y,0);r,b=min(w,x+d),min(h,y+d)
    assert r>l and b>t
    piece=np.pad(image[t:b,l:r],((t-y,y+d-b),(l-x,x+d-r),(0,0)),mode='edge')
    return np.asarray(Image.fromarray(piece).resize((target,target),Image.Resampling.BICUBIC))

def mapmask(win,poly,w,h):
    x,y,d=win
    m=np.zeros((d,d),np.uint8)
    for points in poly:
        p=np.rint(np.array(points).reshape(-1,2)).astype('int32')
        cv2.fillPoly(m,[p-np.array([x,y],np.int32)],1)
    valid=(np.arange(d)+x>=0)&(np.arange(d)+x<w)
    valid=valid[None,:]&((np.arange(d)+y>=0)&(np.arange(d)+y<h))[:,None]
    m[~valid]=0
    return m,valid.astype(np.uint8)

def field(rgb,s):
    h,w=rgb.shape[:2];r=s/max(h,w)
    a,b=round(w*r),round(h*r);x=(s-a)//2;y=(s-b)//2
    small=Image.fromarray(rgb).resize((a,b),Image.Resampling.BICUBIC)
    return np.pad(np.asarray(small),((y,s-b-y),(x,s-a-x),(0,0)),mode='edge'),[x,y,a,b]
