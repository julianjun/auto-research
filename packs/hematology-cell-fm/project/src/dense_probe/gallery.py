"""Local quality review. Display downsampled native-coordinate labels without scoring overlays."""
from .analysis import *
from PIL import Image, ImageDraw, ImageFont
from concurrent.futures import ThreadPoolExecutor
from functools import lru_cache
from html import escape

@lru_cache(None)
def font(sz,bold=False):
    name='Bold' if bold else 'Regular'
    return ImageFont.truetype(f'/usr/share/fonts/opentype/noto/NotoSansCJK-{name}.ttc',sz,index=2)
def txt(draw,xy,s,size=20,color='#11263a',bold=False,anchor='lm'):
    draw.text(xy,str(s),font=font(size,bold),fill=color,anchor=anchor)

def dname(ds):
    return dict(wb='WBCAtt+',wb6='WBCAtt+ 六类',rb='Raabin',ssl1='SSL 域 1',ssl2='SSL 域 2',
                seg='SegPC 裁图',krd='KRD',bm='BM 全前景',bm6='BM 六谱系',bb='BBBC041Seg',uni='UNIVALI')[ds]
def title(src,dst,n):
    return dname(dst)+'  域内' if src==dst else f'{dname(src)} → {dname(dst)}   ·   {n} 张'
def cname(cls):
    return dict(nuc='核',cyto='胞质',platelet='血小板',rbc='红细胞',vacuole='空泡',cell='前景',
                plasma='浆细胞',gran='粒系',ery='红系',lymph='淋巴系',mono='单核系',mega='巨核系')[cls]
colors=np.array([[0,0,0],[0,190,173],[121,62,225],[241,143,0],[237,54,112],[69,150,255],[140,163,0]],'u1')
palette={'both':'#5E677F','v2':'#1464aa','domain':'#c24c22','mid':'#51515c','best':'#137e61'}
categories={'v2':'通用占优','domain':'领域占优','both':'共同低分','mid':'中位差','best':'共同高分'}
bm=['DINOv2-B','DinoBloom-B','RedDino-B','DINOv3-B']

def prediction(logits,patch,r,rows,cols,ds):
    c,g,_=logits.shape
    h,w=r['h'],r['w']
    a,b,t,l=dims(h,w,g*patch)
    def axis(ids,v,span,off):
        p=((ids.astype(np.float32)+.5)*span/v+off)/patch-.5
        i=np.floor(p).astype('i')
        return np.clip(i,0,g-1),np.clip(i+1,0,g-1),p-np.floor(p)
    y,y1,dy=axis(rows,h,a,t);x,x1,dx=axis(cols,w,b,l)
    def line(ind):
        left=logits[:,ind[:,None],x]
        return left+(logits[:,ind[:,None],x1]-left)*dx
    up=line(y);up+=(line(y1)-up)*dy[:,None]
    if ds=='krd':up=np.stack([up[0],np.logaddexp(up[1],up[2])])
    return up.argmax(0).astype('u1')

def overlay(rgb,q,valid):
    v=rgb.copy()
    fg=valid&(q>0)
    v[fg]=.45*v[fg]+.55*colors[q[fg]]
    edge=fg&(cv2.erode(q,np.ones((3,3),'u1'))!=q)
    v[edge]=colors[q[edge]]
    v[~valid]=v[~valid]*.37
    return v

def choose(a,b,group):
    gap=a-b
    selections=[]
    used=set();seen=set()
    def add(key,order,n,ok):
        picks=0
        for unique in (True,False):
            for i in order:
                if picks>=n:return
                if i in used or not ok(i) or (unique and group[i] in seen):continue
                used.add(i);seen.add(group[i]);picks+=1
                selections.append((key,int(i)))
    add('v2',np.argsort(gap,kind='stable'),6,lambda i:gap[i]<0)
    add('domain',np.argsort(-gap,kind='stable'),4,lambda i:gap[i]>0)
    add('both',np.argsort(np.maximum(a,b),kind='stable'),4,lambda i:np.isfinite(gap[i]))
    add('mid',np.argsort(abs(gap-np.nanmedian(gap)),kind='stable'),1,lambda i:np.isfinite(gap[i]))
    add('best',np.argsort(-np.minimum(a,b),kind='stable'),1,lambda i:np.isfinite(gap[i]))
    return selections

def sheet(images,token,src,dst,n,model,values,maps,location):
    ids=images.ids('test');rr=[images.rows[i] for i in ids]
    a,b=values[model],values[bm[0]]
    sel=choose(a,b,[r['group'] for r in rr])
    size=224;w=1820;step=252;start=207
    canvas=Image.new('RGB',(w,start+len(sel)*step+46),'#f0f4f8')
    d=ImageDraw.Draw(canvas)
    d.rectangle((0,0,w,76),fill='#142b43')
    txt(d,(26,37),title(src,dst,n),32,'white',True)
    txt(d,(w-25,37),f'{model}  对  DINOv2-B    /    '+('支持种子 11' if n else '源种子 17'),24,'#d2e9fb',True,'rm')
    x=24
    for k,label_ in enumerate(C['classes'][dst],1):
        d.rectangle([x,94,x+16,110],fill=tuple(colors[k].tolist()))
        txt(d,(x+24,102),cname(label_),19);x+=109
    txt(d,(w-24,102),'暗区忽略   |   差异图中蓝色仅通用正确，橙色仅领域正确，灰色均错',19,'#3c556e',False,'rm')
    txt(d,(25,138),'按单图前景 mIoU 排序。差值为领域减通用，单位为百分点。示例不代表总体显著性。',18,'#516379')
    headers=['原图','真值','DINOv2-B','DinoBloom-B','RedDino-B','DINOv3-B','差异图']
    slots=[180+i*232 for i in range(7)]
    for j,h in enumerate(headers):txt(d,(slots[j]+size//2,177),h,22,'#153451',True,'mm')
    rows=[]
    for order,(cat,i) in enumerate(sel):
        top=start+order*step
        r=rr[i];idx=ids[i]
        rgb=images.get(idx)
        gt=label(images.get(idx,True),dst)
        h,w0=gt.shape;ah,aw,t,l=dims(h,w0,size)
        ry=np.minimum(h-1,((np.arange(ah)+.5)*h/ah).astype('i'))
        rx=np.minimum(w0-1,((np.arange(aw)+.5)*w0/aw).astype('i'))
        rgb=cv2.resize(rgb,(aw,ah),interpolation=cv2.INTER_AREA if max(h,w0)>size else cv2.INTER_LINEAR)
        gt=gt[ry[:,None],rx]
        valid=gt!=255
        pp={m:prediction(maps[m][i],MODELS[m]['patch'],r,ry,rx,dst) for m in bm}
        ca=(pp[model]==gt)&valid;cb=(pp[bm[0]]==gt)&valid
        diff=(rgb*.32).astype('u1');diff[ca&~cb]=[255,130,38];diff[cb&~ca]=[41,162,255];diff[~ca&~cb&valid]=[162,166,173]
        items=[rgb,overlay(rgb,gt,valid)]+[overlay(rgb,pp[m],valid) for m in bm]+[diff]
        d.rectangle((9,top-4,w-9,top+step-9),fill='#ffffff')
        txt(d,(21,top+55),categories[cat],23,palette[cat],True)
        txt(d,(21,top+96),f'{a[i]-b[i]:+.1f} pp',23,palette[cat],True)
        txt(d,(21,top+147),f'样本 {idx}',17,'#52687d')
        if 'field' in r:txt(d,(21,top+174),f'母图 {r["field"]}',16,'#52687d')
        for j,q in enumerate(items):
            canvas.paste(Image.fromarray(q),(slots[j]+l,top+t))
            if 2<=j<=5:
                txt(d,(slots[j]+size//2,top+231),f'{values[bm[j-2]][i]:.1f}%',16,'#2f445c',True,'mm')
        rows.append(dict(condition=token,model=model,group=cat,rank=order+1,index=idx,
                         label_unit=units(dst),delta=as_float(a[i]-b[i]),**{m:as_float(values[m][i]) for m in bm}))
    txt(d,(22,canvas.height-25),'T027     /     仅限本地研究复核     /     单图分数采用原坐标有效像素，图像按比例缩小显示。',17,'#486078')
    for quality in (87,79,70,60):
        canvas.save(location,quality=quality,optimize=True,subsampling=1)
        if location.stat().st_size<2*1024**2:break
    return rows

def group_sheets(root,mode,condition,folder):
    src,dst,n=condition
    token=f'{src}-{dst}-{n}-last'
    if not all((root/m/f'pred-{token}.npy').exists() for m in bm):return []
    images=Images(dst)
    values={m:metrics(read_stats(root,m,token,dst,n)[0])[:,0] for m in bm}
    maps={m:np.load(root/m/f'pred-{token}.npy',mmap_mode='r') for m in bm}
    rows=[]
    for model in bm[1:3]:
        fn=folder/f'{token}-{model}.jpg'
        rows.extend(sheet(images,token,src,dst,n,model,values,maps,fn))
    images.close()
    return rows
def make_gallery(root,mode,folder):
    location=folder/'cases'
    location.mkdir(exist_ok=True)
    output=[]
    with ThreadPoolExecutor(4) as pool:
        for item in pool.map(lambda task:group_sheets(root,mode,task,location),tasks(mode)):output+=item
    table(folder/'examples.csv',output)
    log('overlays',len(output),'selected pairs')
