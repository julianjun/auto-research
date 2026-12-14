"""Read-only post hoc paired slices. Keep image panels within this project."""
from bloom_audit.report import *
from bloom_audit.cells import *
from transfer.heads import apply
from scipy.special import expit
from PIL import ImageDraw,ImageFont
font=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc',14,index=2)
note()
def exp(i):return next(Path('experiments').glob(f'EXP-{i:03d}-*'))
rows=load('cell.json');idx={r['id']:i for i,r in enumerate(rows)}
pairs=read(exp(73)/'matched.csv')
sc=[r for r in read(exp(73)/'cases.csv') if r['kind']=='scale' and r['task']=='size']
slices=[];raw=[];contrast=[];summary={}
def boot(x):
    return interval(x,np.random.default_rng(seed).integers(len(x),size=(10000,len(x))))
for name in C['models']:
    x=np.load(W/f'cell-{name}.npz')['feat'][:,0]
    for j,rd in enumerate(['cls','patch']):
        p=expit(apply(np.load(W/f'{name}-0-size-{rd}.npz'),x[:,j])).ravel()
        def v(k):
            return np.array([p[idx[t[k]]] for t in pairs])
        d=v('second')-v('first')
        for r,delta in zip(pairs,d):raw.append(dict(model=name,readout=rd,**r,delta=delta))
        ss=[r for r in sc if r['model']==name and r['readout']==rd]
        zz=defaultdict(dict)
        for r in ss:
            assert abs(p[idx[r['id']]]-float(r['clean_pos']))<1.e-5
            zz[r['edit']][r['id']]=float(r['change_pos'])-float(r['clean_pos'])
        keys=sorted(zz['large'])
        delta={k:np.array([q[i] for i in keys]) for k,q in zz.items()}
        delta['contrast']=delta['large']-delta['small']
        delta['net']=delta['contrast']-(delta['blank_large']-delta['blank_small'])
        delta['natural']=d
        for k,d0 in delta.items():
            slices.append(dict(model=name,readout=rd,which=k,decrease=int((d0<0).sum()),**boot(d0)))
        if name=='bloom':
            if j==0:base=delta
            else:
                for k in delta:contrast.append(dict(which=k,**boot(base[k]-delta[k])))
        summary[name+'_'+rd]=d.mean()
print(summary)
metrics(**summary)
table(E/'paired.csv',slices);table(E/'natural.csv',raw);table(E/'interaction.csv',contrast)
panel('自然匹配与干预的判大概率方向一致吗？','红细胞较大减较小','百分点',['Bloom CLS','Bloom 图块','DINOv2 CLS','DINOv2 图块'],[[lab,*[round(r['effect']*100,3) for r in slices if r['which']==k]] for k,lab in [('natural','真实匹配'),('contrast','固定同图'),('net','扣除空白变化')]],'真实匹配 1211 对，固定同图 601 张。来自同一母库，无法独立复现。','support')
# Deidentified panels, one true class per row. Never infer disease from individual instances.
def panelimg(file,groups,cols=5,side=142):
    sheet=Image.new('RGB',(cols*side,len(groups)*(side+25)),'white')
    draw=ImageDraw.Draw(sheet)
    for j,(title,items) in enumerate(groups):
        y=j*(side+25)
        draw.text((3,y+3),title,fill='#1d3040',font=font)
        for k,a in enumerate(items[:cols]):
            sheet.paste(Image.fromarray(a).resize((side,side)),(side*k,y+22))
    sheet.save(E/file)
z,ff=kufiles()
cases=[r for r in read(exp(63)/'patients.csv') if r['model']=='bloom' and r['layer']=='12' and r['split']=='ku']
ku=[]
for u in cl:
    a=[r for r in cases if r['truth']==u and r['patch']!=u and r['cls']==u]
    b=[r for r in cases if r['truth']==u and r['patch']==u and r['cls']!=u]
    c=[r for r in cases if r['truth']==u and r['patch']==r['cls']==u]
    x=[r for r in cases if r['truth']==u]
    ku.append(dict(label=u,n=len(x),cls_only=len(a),patch_only=len(b),both_correct=len(c),both_wrong=len(x)-len(a)-len(b)-len(c)))
table(E/'ku.csv',ku)
groups=[]
for title,ok in [('仅 CLS 正确',(1,0)),('仅图块均值正确',(0,1)),('两者都对',(1,1)),('两者都错',(0,0))]:
    q=[r for r in cases if (int(r['cls']==r['truth']),int(r['patch']==r['truth']))==ok]
    q.sort(key=lambda r:key(r['id']))
    seen=set();items=[]
    for r in q:
        if r['group'] in seen:continue
        seen.add(r['group']);items.append(resize(kuimage(z,ff,rows[idx[r['id']]])))
        if len(items)==6:break
    groups.append((title+'   n='+str(len(q)),items))
panelimg('ku.png',groups,6)
del z
a=release()
def rawcell(i):return pair(a,rows[idx[i]])[0]
scal=[r for r in sc if r['model']=='bloom' and r['readout']=='cls' and r['edit']=='large']
loc=[r for r in read(exp(74)/'cases.csv') if r['model']=='bloom' and r['readout']=='cls' and r['task'].endswith('color') and r['edit']=='cyto-purple']
for s,name in [(scal,'scale'),(loc,'local')]:
    groups=[]
    for case in ['10','01','11','00']:
        q=[r for r in s if r['ok']+r['edited_ok']==case]
        q.sort(key=lambda t:-abs(float(t['change_true'])-float(t['clean_true'])))
        groups.append((f'原图与操作后是否正确（1 为对）  {case[0]} / {case[1]}    n={len(q)}',[rawcell(t['id']) for t in q[:6]]))
    panelimg(name+'.png',groups,6)
m=load('mil.json');z,nz=arch(),None
people={p['id']:j for j,p in enumerate(m['pat'])}
c=[r for r in read(exp(70)/'case-pairs.csv') if r['model']=='bloom' and r['cohort'] in ('time','hehr')]
groups=[]
for cohort in ['time','hehr']:
    for y in ['1','0']:
        for label,wrong in [('CLS 错例',1),('CLS 对例',0)]:
            q=[r for r in c if r['cohort']==cohort and r['truth']==y and int((float(r['cls-att_prob'])>=.5)!=int(y))==wrong]
            q.sort(key=lambda r: -float(r['cls-att_loss']) if wrong else float(r['cls-att_loss']))
            if not q:continue
            who=q[0];imgs=[]
            for i in m['bags'][people[who['case']]][0][:6]:
                f=m['rows'][i]['name'];im=Image.open(H/f) if cohort=='hehr' else Image.open(io.BytesIO(z.read(f)))
                imgs.append(resize(im.convert('RGB')))
            groups.append((('时间验证' if cohort=='time' else '跨来源')+' | '+('APL' if y=='1' else '其他 AML')+' | '+label+' | CLS %.2f，图块 %.2f'%(float(who['cls-att_prob']),float(who['patch-att_prob'])),imgs))
panelimg('patients.png',groups,6,120)
