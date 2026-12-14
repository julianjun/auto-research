from .gallery import *
from collections import Counter
import csv
short={'last':'第 12 层 + BN','nobn':'去掉 BN','four':'末四层拼接','l6':'第 6 层','l9':'第 9 层'}
def condition(key):return key['src'],key['dst'],key['shots'],key['head']
def condition_text(s,d,k,h):return title(s,d,k)+('  /  '+short[h] if h!='last' else '')
def keys(mode):
    return [(s,d,n,h) for s,d,n in tasks(mode) for h in (C['layers'] if mode=='depth' else ['last'])]
def order_models():
    return [f'{m}-{size}' for size in ('S','B') for m in ['DINOv2','DinoBloom','RedDino','DINOv3']]
def fmt(v):return '—' if v is None else f'{v:.2f}'
def interval(row,field='mIoU'):
    return f"{fmt(row[field])} ± {fmt(row[field+'_sd'])} [{fmt(row[field+'_lo'])}, {fmt(row[field+'_hi'])}]"

def matrix(mode,diff,folder,ref='DINOv2'):
    lookup={(condition(r),r['model']):r for r in diff if r['ref'].startswith(ref+'-')}
    models=['DinoBloom-S','RedDino-S','DinoBloom-B','RedDino-B']
    rows=[key_ for key_ in keys(mode) if any((key_,m) in lookup for m in models)]
    if not rows:return
    gap=60 if mode=='fov' else 52
    left=585 if mode=='depth' else 418;col=326
    w=left+4*col+24;h=245+gap*len(rows)+62
    img=Image.new('RGB',(w,h),'white');d=ImageDraw.Draw(img)
    label_={'crop':'单细胞和已知位置的分割','fov':'整幅视野分割','depth':'读出设置与分割差距'}[mode]
    d.rectangle((0,0,w,96),fill='#132e48')
    txt(d,(30,46),f'{label_}   /   领域模型相比同档 {ref} 的前景 mIoU 差值',34,'white',True)
    txt(d,(w-27,47),'T027   ·   百分点',22,'#b3deee',True,'rm')
    txt(d,(28,125),'点为跨种子平均差值，线为分组配对 95% 区间。蓝色为通用领先，橙色为领域领先，灰色为区间含零。',22)
    if mode=='depth':
        note='基准为第 12 层加 BN。除去掉 BN 外，其他读出均使用 BN。四层拼接也改变了通道数。'
    elif mode=='crop':
        note='同库和直接迁移各用 3 个源种子。1 张与 5 张均从源种子 17 更新，使用 5 组嵌套支持样本。'
    else:
        note='骨髓按 98 名测试患者重抽样。BBBC041Seg 为混合前景。UNIVALI 仅作描述，缺少原始母图链。'
    txt(d,(28,158),note,19,'#506478')
    lim=max(2.5,math.ceil(max(abs(r[k]) for r in lookup.values() for k in ['mIoU_lo','mIoU_hi'])/2.5)*2.5)
    half=83
    for j,m in enumerate(models):
        x=left+j*col
        txt(d,(x+col//2,194),m,24,'#14324d',True,'mm')
        for tick in [-lim,0,lim]:
            txt(d,(x+110+int(half*tick/lim),222),f'{tick:g}',16,'#64778c',False,'mm')
    txt(d,(26,209),'测试条件',21,'#14324d',True)
    for i,key_ in enumerate(rows):
        s,t,n,kind=key_
        y=245+gap*i
        d.rectangle((16,y,w-14,y+gap-1),fill=('#f1f5f8' if i%2==0 else '#ffffff'))
        if i and (mode=='depth' and kind=='last' or mode=='crop' and s!=t and n==0):
            d.line((16,y,w-14,y),fill='#c4d1db',width=2)
        text_=title(s,t,n)
        if mode=='depth':text_+='   /   '+short[kind]
        txt(d,(26,y+gap//2),text_,20,'#1b3249',s==t and kind=='last')
        for j,m in enumerate(models):
            x=left+j*col
            d.line((x,y,x,y+gap-1),fill='#dce3ea')
            d.line((x+110,y,x+110,y+gap-1),fill='#a4b6c7',width=1)
            if (key_,m) not in lookup:
                txt(d,(x+207,y+gap//2),'缺测',18,'#617486');continue
            r=lookup[key_,m]
            v,lo,hi=[r[k] for k in ('mIoU','mIoU_lo','mIoU_hi')]
            color='#ae4316' if lo>0 else '#1163a6' if hi<0 else '#687480'
            pos=lambda a:x+110+int(half*a/lim)
            mid=y+gap//2
            d.line((pos(lo),mid,pos(hi),mid),fill=color,width=4)
            for xx in [pos(lo),pos(hi)]:d.line((xx,mid-6,xx,mid+6),fill=color,width=2)
            d.ellipse((pos(v)-6,mid-6,pos(v)+6,mid+6),fill=color)
            txt(d,(x+col-15,mid),f'{v:+.2f}',21,color,True,'rm')
    txt(d,(25,h-32),'每行单独解释。区间基于 2,000 次重抽样，未做多重校正。不同类别定义、放大倍率与训练来源不能合并排名。',18,'#4a6177')
    img.save(folder/f'gaps-{ref}.png',optimize=True)

def display(mode,overview,diff,folder):
    if mode=='crop':
        cols=[('wb','wb',0,'last'),('rb','rb',0,'last'),('ssl1','ssl1',0,'last'),('ssl2','ssl2',0,'last'),
              ('seg','seg',0,'last'),('wb','rb',0,'last'),('rb','wb',0,'last'),('wb','seg',0,'last')]
        labels=['WBCAtt+','Raabin','SSL 域 1','SSL 域 2','SegPC','WB→Raabin','Raabin→WB','WB→SegPC']
        headline='同一颗细胞上，血液模型能否更好地分出核和胞质？'
        caption='前五列为域内，末三列为换库直接评测，均取 3 个训练种子平均。SegPC 给定位置。原生六类和少样本结果见附表。'
    elif mode=='fov':
        cols=[('bm','bm',0,'last'),('bm6','bm6',0,'last'),('bb','bb',0,'last'),('bm','uni',0,'last')]
        labels=['骨髓前景','骨髓六谱系','BBBC 混合前景','骨髓→UNIVALI']
        headline='整张涂片视野中，血液权重是否仍能保留优势？'
        caption='按任务分列。骨髓按患者隔离，BBBC 含红白细胞。末列同时换来源和标注定义，仅作描述。'
    else:
        cols=[('wb','rb',0,h) for h in C['layers']]
        labels=[short[h] for h in C['layers']]
        headline='从 WBCAtt+ 直接换到 Raabin，改变读出会改变排名吗？'
        caption='同源验证集只为主头选学习率，其余头沿用。其余七种条件、配对变化区间和空间诊断另列。'
    lookup={(condition(r),r['model']):r['mIoU'] for r in overview}
    rows=[[m]+[round(lookup[k,m],2) if (k,m) in lookup else None for k in cols] for m in order_models()]
    panel=dict(priority='normal' if mode=='depth' else 'main',title=headline,label='前景 mIoU',unit='%',columns=labels,rows=rows,caption=caption)
    write(folder/'panel.json',panel)
    focus={'crop':('wb','wb','WBCAtt+'),'fov':('bm','bm','BM'),'depth':('wb','rb','WB到Raabin')}[mode]
    headline={}
    for row in diff:
        if condition(row)==(*focus[:2],0,'last') and row['ref']=='DINOv2-B':
            headline[focus[-1]+'_'+row['model']+'_差值']=round(row['mIoU'],3)
    write(folder/'headlines.json',dict(overall=headline))
