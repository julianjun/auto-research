from dense_transfer.masks import *
setup()
summary=[];slices=[]
for split in ['pv','bv','bq','ptpv']:
    ids=ci(split);w=macro(ids)
    vals=scores(ids)
    s=w@vals
    dead=sum(original(c)[1].sum()!=cells[c][1]['area'] for c in ids)
    row=dict(split=split,units=len(w),cells=len(ids),beyond_crop=dead,**dict(zip(cols,s.mean(0))),**paired(s[:,0]))
    print(row);summary.append(row)
    slices+=report_slices(vals,ids,split=split)
    save(ROOT/f'ellipse-{split}.json',dict(ids=ids,scores=vals))
table(OUT/'ellipse.csv',summary);table(OUT/'slices.csv',slices)
metrics(bm=summary[2]['dice'],pcmmd=summary[3]['dice'])
panel('只知道框能勾多准','Dice',['BM 第一折','PCMMD 轮廓组'],[['框内椭圆',*[round(100*r['dice'],2) for r in summary[2:]]]],'只用真值框。BM 按患者，PCMMD 按母视野平均。',priority='support')
