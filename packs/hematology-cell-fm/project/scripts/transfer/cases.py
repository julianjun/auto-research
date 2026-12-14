"""Paired local-only inspection atlas. The numeric contact sheet contains no original images."""
from transfer.results import *
from transfer.encoder import Encoder
from PIL import Image,ImageDraw,ImageFont
from io import BytesIO
import torch,base64
P=manifest('pbc');source=np.load(OUT/'pbc.npy',mmap_mode='r')
F=OUT/'inspection';F.mkdir(exist_ok=True)
names={'ku':'KU-Optofil','wbc':'WBCBench 原图','cy':'CytologIA','mf':'Multi-focus'}
title=['淋巴误报中性粒，最近邻纠正','淋巴原判正确，最近邻改成单核','DinoBloom 误判，DINOv2 正确','DinoBloom 正确，DINOv2 误判','DinoBloom 与 DINOv2 都误判']
def match(ds,records,y,p,q,r):
    cases=[(y==2)&(p==4)&(q==2),(y==2)&(p==2)&(q==3),(p!=y)&(r==y),(p==y)&(r!=y),(p!=y)&(r!=y)]
    used=set();out=[];g=col(records,'group')
    for j,mask in enumerate(cases):
        ok=(p==y)&(q==y) if j<2 else (p==y)&(r==y)
        a=[i for i in np.where(mask)[0] if i not in used]
        a.sort(key=lambda i:key('case-2026-'+ds+records[i]['name']))
        best=None
        for i in a:
            pool=[k for k in np.where(ok&(y==y[i]))[0] if k not in used and k!=i and (ds!='cy' or g[k]!=g[i])]
            if not pool:continue
            same=[k for k in pool if g[k]==g[i]] if ds!='cy' else []
            if not same and best is not None:continue
            def dist(k):
                return (int(records[k]['sub']!=records[i]['sub']),sum(abs(float(records[k].get(t) or 0)-float(records[i].get(t) or 0)) for t in ('area','offset')),key('control-2026-'+records[k]['name']))
            best=i,min(same or pool,key=dist),bool(same)
            if same or ds=='cy':break
        if best is not None:
            i,k,same=best;out.append((j,i,k,same));used.update([i,k])
    return out

def uri(arr):
    stream=BytesIO();Image.fromarray(np.asarray(arr,dtype=np.uint8)).save(stream,format='PNG')
    return 'data:image/png;base64,'+base64.b64encode(stream.getvalue()).decode()

def img(x,alt,cls=''):
    return f'<figure><img class="{cls}" src="{uri(x)}" alt="{alt}"><figcaption>{alt}</figcaption></figure>'

def scale(x):
    l,h=np.quantile(x,[.01,.99],axis=tuple(range(x.ndim-1)))
    return (np.clip((x-l)/np.maximum(h-l,1e-10),0,1)*255).astype('uint8')

def patches(a,r):
    u=a.reshape(-1,384).astype(float);u-=u.mean(0)
    left,s,vt=np.linalg.svd(u,full_matrices=False)
    pcs=left[:,:3]*s[:3]*np.sign(vt[np.arange(3),np.abs(vt[:3]).argmax(1)])
    rgb=scale(pcs).reshape(2,16,16,3)
    norm=scale(r.reshape(-1,1)).reshape(2,16,16,1).astype(float)/255
    heat=((1-norm)*np.array([12,40,72])+norm*np.array([255,203,72])).astype('uint8')
    return rgb,heat,float((s[:3]**2).sum()/(s**2).sum())

def main_page():
    enc=Encoder('bloom')
    html=['''<!doctype html><html lang="zh"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>同类细胞成败配对</title><style>
body{background:#edf1f3;color:#152b3b;font:16px/1.65 system-ui,sans-serif;margin:auto;max-width:1100px;padding:24px}
article{background:white;padding:20px;border-radius:12px;margin-bottom:16px}h1,h2,h3{line-height:1.35}
small,figcaption{color:#405868}section{display:grid;grid-template-columns:repeat(4,1fr) 1.15fr;gap:12px;border-top:1px solid #ddd;padding:14px 0}figure{margin:0}img{width:100%;display:block}img.map{image-rendering:pixelated}b{color:#006b69}select{padding:7px;margin:4px}aside{position:sticky;top:0;background:#edf1f3;padding:8px 0}
@media(max-width:680px){section{grid-template-columns:1fr 1fr}section div{grid-column:span 2}}</style>
<h1>同类细胞，哪些判对，哪些判错？</h1><p>仅限本地复核，切勿转发。每组先列指定情形，再列同类成功图。前两组对照两种读出，后三组对照两个主干。按固定散列取样，优先同患者或血片，同类内优先匹配亚型、面积和偏心。CytologIA 没有血片键。展示输入和训练集最近邻，不显示原始编号。</p>
<p>颜色来自这一对图的联合 patch PCA。两图共享三个轴，跨对颜色无共同语义。范数图显示末层 LayerNorm 前的空间向量，黄色较高。二者只供定位。LR 是源加权线性头，NN 是源标准化余弦最近邻。分差取淋巴减中性粒的原始分数，不是概率。</p>
<p>BA 嗜碱粒　EO 嗜酸粒　LY 淋巴　MO 单核　NEU 中性粒</p><aside><select id="ds"><option value="">全部来源</option>''']
    html+=['<option value="'+d+'">'+name+'</option>' for d,name in names.items()]
    html+=['</select><select id="mode"><option value="">全部情况</option>']+[f'<option value="{j}">{t}</option>' for j,t in enumerate(title)]+['</select></aside>']
    meta=[];sheet=Image.new('RGB',(1050,1170),'white');pen=ImageDraw.Draw(sheet)
    font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',17)
    pen.text((18,8),'DinoBloom-S   |   Joint PCA  +  token norm       left: selected     right: matched success',fill='#162e44',font=font)
    for j,t in enumerate(['1  LY restored','2  LY lost to MO','3  Bloom error','4  DINOv2 error','5  Both wrong']):
        pen.text((15+j*207,41),t,fill='#0d675c',font=font)
    for row,ds in enumerate(C['external']):
        records=manifest(ds);y=labels(records);p=get(ds,'bloom');q=get(ds,'dino');r=get(ds,'red')
        lr=p['12.cls'].argmax(1);nn_=p['nn'];di=q['12.cls'].argmax(1)
        pairs_=match(ds,records,y,lr,nn_,di)
        idx=np.array([v for _,i,k,_ in pairs_ for v in [i,k]])
        x=np.load(OUT/f'{ds}.npy',mmap_mode='r')[idx].copy()
        with torch.inference_mode():
            a,norm=enc.forward(x,spatial=True,check=True)
            a=a.cpu().numpy();norm=norm.cpu().numpy()
        pen.text((14,69+row*274),ds.upper(),fill='#162e44',font=font)
        for u,(j,i,k,same) in enumerate(pairs_):
            rgb,heat,frac=patches(a[u*2:u*2+2],norm[u*2:u*2+2])
            basis='同组' if same else ('不同图像组' if ds=='cy' else '跨组')
            html.append(f'<article data-ds="{ds}" data-mode="{j}"><h3>{names[ds]} · {title[j]}</h3><small>{basis}配对　前 3 个主成分解释 {frac:.1%} 的方差</small>')
            for l,v in enumerate((i,k)):
                neighbor=p['neighbor'][v]
                assert P[neighbor]['split']=='train' and P[neighbor]['label']==CL[nn_[v]]
                code=key(ds+records[v]['name'])[:9]
                status='指定样本' if l==0 else '成功参照'
                html.append('<section>'+img(x[2*u+l],status+' · 真值 '+CL[y[v]])+img(source[neighbor],'源最近邻 · '+CL[nn_[v]])+img(rgb[l],'配对 PCA','map')+img(heat[l],'空间向量范数','map'))
                margin=p['12.cls'][v,2]-p['12.cls'][v,4]
                html.append(f'<div><b>Bloom LR　{CL[lr[v]]}</b><br>Bloom NN　{CL[nn_[v]]}<br>DINOv2　{CL[di[v]]}<br>RedDino　{CL[r["12.cls"][v].argmax()]}<br>LY − NEU　{margin:+.2f}<br><small>{code}</small></div></section>')
                meta.append(dict(dataset=ds,case=j,role=l,row=v,code=code,matched_group=int(same),truth=CL[y[v]],lr=CL[lr[v]],nn=CL[nn_[v]],dino=CL[di[v]],neighbor=neighbor,pc_fraction=frac,norm_ratio=float(norm[2*u+l].max()/np.median(norm[2*u+l]))))
                px=14+j*207+l*98;py=98+row*274
                for off,a0 in enumerate([rgb[l],heat[l]]):
                    sheet.paste(Image.fromarray(a0).resize((94,94),Image.Resampling.NEAREST),(px,py+off*96))
                pen.text((px,py+194),CL[y[v]]+'>'+CL[lr[v]],font=font,fill='#18344b')
            html.append('</article>')
        print(ds,'pairs',len(pairs_),'same group',sum(z[-1] for z in pairs_))
    html.append('''<script>const d=document.querySelector('#ds'),m=document.querySelector('#mode');function show(){for(const a of document.querySelectorAll('article'))a.hidden=!!((d.value&&d.value!==a.dataset.ds)||(m.value&&m.value!==a.dataset.mode))}d.onchange=m.onchange=show</script></html>''')
    (F/'cases.html').write_text(''.join(html))
    sheet.save(F/'maps.png')
    table(F/'paired-cases.csv',meta)
    metrics(pairs=len(meta)//2,same_group=sum(t['matched_group'] for t in meta)//2)

if __name__=='__main__':
    logconfig()
    os.environ['CUDA_VISIBLE_DEVICES']='3'
    main_page()

