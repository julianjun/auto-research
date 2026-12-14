"""Local report, no network resources. All exact tables use percent or percentage points."""
from .plots import *
from pathlib import Path
import itertools

notes={
 'wb':'按官方名单。删除训练 4 张、验证 2 张与测试完全相同的底图。测试 3,099 张、3,098 组。分区内重复底图计分总权重为 1。PBC 底图是 DinoBloom 明确留出来源。',
 'rb':'按 54 个采集前缀分区，测试仅 11 组。两种领域模型均列过该来源，具体图像未知。前缀无法证明患者独立。另 218 张仅有整细胞标注。',
 'ssl1':'作者专家掩膜。仅能按原图分组。SSL 来源列入 DinoBloom，原文 300 张与现版两域合计 400 张不同，标 * 表示接触域与具体图片不明。来源为 Jiangxi Tecom Science Corporation, China。',
 'ssl2':'作者专家掩膜。原图分组，测试 20 张。5 张标签中的 304 个额外灰度像素忽略。SSL 接触状态同域 1。来源为 CellaVision blog。',
 'seg':'作者验证集是本轮留出，按母视野隔离。给定实例框长边的 1.5 倍方形裁图。框外和其他实例忽略，1 个完全重叠目标无可评前景。只测已知位置，不测检出。RedDino 所列 MiMM_SBILab 与此库是否重合未知。',
 'krd':'同原图组隔离，600 张中 120 张用于支持，480 张作共同测试。JPEG 掩膜灰度达到 128 作为前景。先合并核质概率，仅测整细胞。',
 'bm':'作者五折第 1 折测、第 2 折验、其余训练。5 张无实例图不作阴性。按患者重抽样。前景为标注实例并集，六谱系另拟合且忽略部分类型及冲突像素。',
 'bb':'原图组隔离，混合红细胞、白细胞和感染细胞，不能解释为红细胞单项结果。无患者隔离证据。原图 CC BY-NC-SA 3.0，仅供本地非商业研究。',
 'uni':'仅测 BM 前景头直接迁移。官方测试图剔除无白细胞及精确或近重复候选，限 500 组。比较原图及旋转翻转的感知哈希，64 位汉明距离 ≤8 视为候选。缺少增强母图链，未证实为独立原图，标注定义也改变。'
}
unit_names={'patient':'患者','parent_field':'母视野','acquisition_prefix':'采集前缀','image_group':'同原图组','release_candidate':'发布候选组'}
def inputs(folder,root,mode,models):
    used=list(dict.fromkeys(base(x) for pair in tasks(mode) for x in pair[:2]))
    meta=[];support=[]
    for ds in used:
        for part in ['train','val','test','excluded']:
            rr=selected(ds,part)
            if not rr:continue
            meta.append(dict(dataset=ds,split=part,images=len(rr),groups=len({r['group'] for r in rr}),
                             unique=len({r['sha'] for r in rr}),unit=unit_names[units(ds)],
                             **{m:status(m,ds) for m in ('DinoBloom','RedDino','DINOv2','DINOv3')},note=notes[ds]))
        per=[]
        for i,r in enumerate(data(ds)):
            per.append(dict(index=i,name=r['name'],split=r['split'],release=r['release'],group=r['group'],sha=r['sha'],
                            weight=r['weight'],height=r['h'],width=r['w'],objects=r['objects'],field=r.get('field'),origin=r.get('origin'),
                            excluded=r.get('invalid','exact duplicate across partitions' if r['split']=='excluded' else '')))
        dest=folder/'lists';dest.mkdir(exist_ok=True)
        table(dest/(ds+'.csv'),per)
        if mode=='crop':
            configs=[read(root/m/f'support-{ds}.json') for m in models if (root/m/f'support-{ds}.json').exists()]
            if not configs:continue
            assert all(c==configs[0] for c in configs)
            config=configs[0]
            for seed,ids in config['ids'].items():
                assert len({data(ds)[i]['group'] for i in ids})==5 and all(data(ds)[i]['split']=='train' for i in ids)
                for j,i in enumerate(ids):
                    support.append(dict(target=ds,seed=seed,position=j+1,one_shot=int(j==0),five_shot=1,
                                        image_index=i,objects=data(ds)[i]['objects'] if ds!='seg' else 1,**{k:v for k,v in config.items() if k!='ids'}))
    table(folder/'sources.csv',meta);table(folder/'support.csv',support)
    return used

def detail_depth(folder,root,models):
    def gather(fname):
        rows=[]
        for m in models:
            p=root/m/fname
            if p.exists():
                with open(p) as f:rows.extend(dict(model=m,**r) for r in csv.DictReader(f))
        return rows
    geo=gather('geometry.csv')
    bn=gather('bn.csv')
    table(folder/'bn.csv',bn)
    table(folder/'patches.csv',geo)
    if not geo:return
    collection=defaultdict(list)
    for row in geo:collection[(row['model'],row['dataset'],row['block'])].append(row)
    summaries=[];fixed={}
    for (model,ds,layer),rows in collection.items():
        ids=sorted(int(r['image_index']) for r in rows)
        assert ids==fixed.setdefault(ds,ids) and len(ids)==64
        rec=dict(model=model,dataset=ds,block=layer,images=len(rows),zero=sum(int(r['zero_spectrum']) for r in rows))
        for label_ in ('effective_rank','near_p25','near_p50','near_p75','far_p25','far_p50','far_p75','frac_gt_3x','p99_over_med'):
            v=[float(r[label_]) for r in rows if r[label_]]
            if not v:continue
            for t,p in zip(('p25','p50','p75'),np.quantile(v,[.25,.5,.75])):rec[label_+'_'+t]=as_float(p)
        summaries.append(rec)
    table(folder/'diagnostics.csv',summaries)

def write_index(mode,folder,overview,diff,changes,used,models):
    heading={'crop':'单细胞与框裁图','fov':'全视野与跨库外测','depth':'批归一化及读出深度'}[mode]
    html=['''<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><style>
    body{margin:0;background:#f1f5f9;color:#142d42;font:16px/1.6 system-ui,"Noto Sans CJK SC",sans-serif}main{max-width:1280px;margin:auto;padding:22px}
    article,details{padding:20px;background:white;margin:15px 0;border:1px solid #dee7ef;border-radius:10px}
    table{border-collapse:collapse;font-size:14px;width:100%;font-variant-numeric:tabular-nums}td,th{padding:7px;text-align:right;border-bottom:1px solid #dbe5ee;white-space:nowrap}
    th,td:first-child{text-align:left}th{background:#e8f1f6}td:first-child{font-weight:600}summary{font-weight:600;font-size:18px;cursor:pointer}
    h1,h2{margin:0 0 12px}a{color:#095e9b;text-underline-offset:4px}a:hover{color:#bf4400}img{width:100%}.scroll{overflow-x:auto}.plus{color:#a53d12}.minus{color:#1164a8}
    small{color:#4e6476}.tag{display:inline-block;padding:5px 10px;margin:4px;background:#e9f2fb;border-radius:7px}
    </style><main>''']
    def a(href,c):return '<a class="tag" href="'+escape(href)+'">'+escape(c)+'</a>'
    html.append(f'<title>T027 · {heading}</title><article><h1>{heading}</h1><p>同档血液模型与通用 DINO 在相同图像上的分割表现如何？</p>')
    html.append(f'<p>本页含 {len(overview)} 个已计分条件和 {len(diff)} 项配对比较。每个模型、任务、迁移方向、标注数量和读出设置分别计数。冻结骨干，等空间网格，线性读出。所有图像仅限本地查阅。</p>')
    html.append('<p>前景 mIoU 按原坐标累计每类交并，再对前景类别等权平均。分数用百分数，差值用百分点。数值为均值 ± 种子样本标准差，方括号内为 2,000 次分组配对重抽样 95% 区间。区间以本次固定支持集和种子为条件，未校正多重比较。域内和直接迁移各 3 个种子，少样本从源种子 17 独立适配 5 组，1 张嵌套在 5 张里。</p>')
    html.append('<p>边界取类内四邻域，忽略区和图像外侧不产生边缘。按原图 2 或 4 像素欧氏距离双向匹配。跨倍率的容差不等同。所有学习率仅据源验证集确定，短程结果不代表收敛上限。</p>')
    labels={'scores':'分数与区间','paired':'领域减通用','change':'相对主头变化','strata':'面积及实例数分层','lr':'源验证与训练损失','support':'支持集','seeds':'各种子','denominators':'每类分母','examples':'逐图索引','sources':'分区及接触状态','diagnostics':'空间诊断','bn':'BN 偏移','patches':'逐图空间统计','missing':'条件缺项'}
    for k,v in labels.items():
        if (folder/(k+'.csv')).is_file():html.append(a(k+'.csv',v))
    html.append('</article>')
    for ref in ('DINOv2','DINOv3'):
        if (folder/f'gaps-{ref}.png').exists():html.append(f'<details {"open" if ref=="DINOv2" else ""}><summary>与同档 {ref} 的差距</summary><img src="gaps-{ref}.png"></details>')
    html.append('<article><h2>解读限制与原始名单</h2><p>Seen 对应论文明确列出的数据来源，Held-out 仅表示明确声明留出。Unknown 表示无法核实，不能算作未接触。除骨髓患者外，其余分区不主张患者独立。</p>')
    for ds in used:html.append('<p>'+a('lists/'+ds+'.csv',dname(ds))+' '+notes[ds]+'</p>')
    if mode=='fov':html.append('<p>UNIVALI 没有可核实的支持图与查询图母图隔离，按批准条件只列直接外测。Backes 核掩膜尚无明确研究许可，且与 BCCD 共享 364 张照片，域内及迁移均缺测。</p>')
    if mode=='depth':html.append('<p>诊断取每库开发集固定 64 张，按组轮取。只保留整块有效的 patch。按图计算中心化奇异谱的有效秩、相邻四方向与至少半幅距离的余弦分位数，以及末归一化前范数超过图内中位数 3 倍的占比。BN 偏移比较查询特征与源头缓冲区，包括实际进入头的补边位置，不回写统计量。change 表为相对末层加 BN 的领域差值变化，同一批测试组配对。</p>')
    html.append('<p>原生六类和核质三类分别训练。分层界点取源训练集面积占可评区比例和实例数三分位。无实例信息或源中为常数时不分实例数。错例按首种子逐图排序，优先不同母图，两个领域模型分开显示。</p></article>')
    html.append('<h2>逐条件对照与本地叠图</h2>')
    for key_ in keys(mode):
        src,dst,n,kind=key_
        rows=[r for r in overview if condition(r)==key_]
        if not rows:continue
        name=title(src,dst,n)+(f' · {short[kind]}' if mode=='depth' else '')
        html.append('<details><summary>'+name+f'　<small>{rows[0]["n_images"]} 张 / {rows[0]["n_groups"]} {unit_names[units(dst)]}</small></summary>')
        html.append('<div class="scroll"><table><tr><th>模型</th><th>前景 mIoU</th><th>Macro-Dice</th><th>BF 2px</th><th>BF 4px</th>'+''.join(f'<th>{cname(cls)} IoU</th>' for cls in C['classes'][dst])+'</tr>')
        for r in rows:
            html.append('<tr><td>'+r['model']+'</td><td>'+interval(r)+'</td>'+''.join('<td>'+fmt(r[k])+'</td>' for k in ['Dice','BF2','BF4']+['IoU_'+cls for cls in C['classes'][dst]])+'</tr>')
        html.append('</table></div><div class="scroll"><table><tr><th>领域减通用</th><th>前景 mIoU 差值</th><th>Dice 差值</th><th>BF 2px 差值</th><th>BF 4px 差值</th></tr>')
        for r in diff:
            if condition(r)!=key_:continue
            cls={'behind':'minus','ahead':'plus','unclear':''}[r['sign']]
            html.append(f'<tr><td>{r["model"]} − {r["ref"]}</td><td class="{cls}">'+interval(r)+'</td>'+''.join('<td>'+fmt(r[k])+'</td>' for k in ('Dice','BF2','BF4'))+'</tr>')
        html.append('</table></div>')
        if kind=='last':
            for m in bm[1:3]:
                path=f'cases/{src}-{dst}-{n}-last-{m}.jpg'
                if (folder/path).exists():html.append(a(path,m+' 与 DINOv2-B 逐图对照'))
        html.append('</details>')
    html.append('<article><small>使用 Meta DINOv3，遵守 DINOv3 License。SSL 数据源致谢 Jiangxi Tecom Science Corporation, China 和 CellaVision blog。完整协议、权重 SHA-256 与发布说明见课题 T027 本地档案。仅供本地非商业研究。</small></article></main></html>')
    (folder/'index.html').write_text('\n'.join(html))
