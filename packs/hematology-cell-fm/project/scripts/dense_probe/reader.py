"""Generate a fully local comparison page from verified ledger exports."""
from dense_probe.report import *
import re
names=['01　单细胞与框裁图','02　全视野','03　读出与层深']
info={
 'wb-rb':'由 WBCAtt+ 迁到 Raabin。原图共 188 张，来自 11 个采集前缀。直接迁移时，大档 DinoBloom 相对 v2 在小目标组落后更多。两种领域权重都列过 Raabin 来源。',
 'rb-wb':'反向从 Raabin 迁到 WBCAtt+。测试 3,099 张、3,098 个同图组。查看少样本时请留意支持组之间的标准差。',
 'bm6-bm6':'单核系和巨核系难度很高。测试仅 12 张视野含巨核系，来自 10 人。此前景均值不包括背景和忽略类别。',
 'bm-uni':'来源、倍率和标注定义都改变。发布方使用过增强，缺完整母图链。仅保留 500 个候选组的直接外测，不作独立复现。',
}
def run(j,code):
    p,=Path('experiments').glob(f'EXP-{code}-*')
    assert (p/'exit_code').read_text().strip()=='0'
    path=os.path.relpath(p,ROOT)+'/'
    pairs={}
    count=0
    for table_ in ('scores','paired'):
        with (p/(table_+'.csv')).open() as f:
            for row in csv.DictReader(f):
                s,d=row['src'],row['dst'];group=f'{s}-{d}'
                label=title(s,d,0).split('   ·')[0]
                metric=dict(mIoU='前景 mIoU',Dice='Macro-Dice',BF2='Boundary F1 · 2 px',BF4='Boundary F1 · 4 px')
                metric.update({'IoU_'+c:cname(c)+' IoU' for c in C['classes'][d]})
                q=pairs.setdefault(group,dict(label=label,single=s==d,unit=unit_names[units(d)],rows={},
                                              metrics=metric,note=info.get(group,notes[base(d)])))
                variant=row['head'] if j==2 else row['shots']
                choice=q['rows'].setdefault(variant,dict(score={},diff={}))
                k=row['model']
                if table_=='paired':k+='/'+row['ref']
                else:count+=1
                sub=choice['score' if table_=='scores' else 'diff']
                assert k not in sub
                sub[k]={key_:v for key_,v in row.items() if v!='' and
                        (key_ in ['n_images','n_groups','n_seeds','target_exposure'] or any(key_==m or key_.startswith(m+'_') for m in metric))}
    for group,task in pairs.items():
        for v,choice in task['rows'].items():
            for m in ('DinoBloom','RedDino'):
                assert (p/'cases'/f'{group}-{v if j!=2 else 0}-last-{m}-B.jpg').is_file()
            assert len(choice['score'])==len(choice['diff'])==8
    return dict(pairs=pairs,path=path,title=names[j],code='EXP-'+str(int(code)-1).zfill(3),count=count)

def main():
    codes=sys.argv[1:]
    runs=[run(i,code) for i,code in enumerate(codes)]
    template=Path(__file__).with_name('reader.html').read_text()
    body=json.dumps(runs,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
    file=ROOT/('results.html' if len(codes)==3 else 'preview.html')
    file.write_text(template.replace('__DATA__',body))
    print(file,file.stat().st_size,[r['count'] for r in runs])
    for ref in re.findall(r'\]\(([^)]+)\)',(ROOT/'results.md').read_text()):
        assert (ROOT/ref).is_file(),ref
if __name__=='__main__':main()
