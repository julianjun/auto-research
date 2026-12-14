"""Render an offline aggregate-only report. No row IDs, images, remote resources or patient metadata."""
from transfer.common import *
import shutil
BASE=Path("research/baselines/frozen-transfer")
PACK=BASE/"tables"
PACK.mkdir(exist_ok=True)
public=['timing','source-scores','classification','classification-deltas','mapping','switch','subtypes','ordering','ordering-deltas',
        'composition','composition-deltas','readout-tv','tv-components','geometry','geometry-deltas','geometry-standardized',
        'focus-results','focus-deltas','morphology','morphology-deltas','attribute-prior','transitions','transition-deltas','ly-paired','ly-rates','ly-switch']
for name in public:
    src=OUT/(name+'.csv')
    assert not set(read(src)[0]).intersection({'name','patient_id','patient_hash','row','group','sha','image_id'})
    shutil.copyfile(src,PACK/src.name)
subset={name:read(PACK/(name+'.csv')) for name in ['ly-rates','ly-paired','classification','composition','focus-results']}
subset['classification']=[r for r in subset['classification'] if r['primary']=='1' or r['readout'] in ['nn','unweighted','12.concat','12.mean']]
html=(Path(__file__).with_name('report.html')).read_text()
(BASE/'report.html').write_text(html.replace('__PUBLIC__',json.dumps(subset,ensure_ascii=False,separators=(',',':'))))
save(BASE/'tables.json',{p.name:sha(p) for p in sorted(PACK.glob('*.csv'))})
print('aggregate tables',len(public))

