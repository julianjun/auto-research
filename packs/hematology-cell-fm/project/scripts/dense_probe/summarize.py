"""Postprocess a single approved run with CPU-only code. Never load a trainable model."""
from dense_probe.report import *

def main(root,mode):
    save_meta()
    assert root!=OUT
    while not (root/'exit_code').exists():
        if time.time()-read(root/'budget.json')['stamp']>120:raise RuntimeError('missing worker heartbeat')
        time.sleep(5)
    if int((root/'exit_code').read_text())!=0:raise RuntimeError('worker failure')
    assert read(root/'budget.json')['mode']==mode
    models=[m for m in C['models'] if (root/m).exists()]
    complete=[m for m in models if (root/m/'done.json').is_file()]
    log('reporting',root,mode,complete)
    used=inputs(OUT,root,mode,models)
    rows,deltas,changes=log_summary(mode,root,models,OUT)
    if mode=='depth':detail_depth(OUT,root,models)
    missing=[]
    for s,d,n,h in keys(mode):
        for model in C['models']:
            if not any(condition(r)==(s,d,n,h) and r['model']==model for r in rows):
                missing.append(dict(src=s,dst=d,shots=n,head=h,model=model,reason='未在计算预算内完成'))
    if mode=='fov':
        for n in (1,5):missing.append(dict(src='bm',dst='uni',shots=n,head='last',model='all',reason='缺可核的增强母图对应，按协议只做直接外测'))
        for s,ns in [('Backes',[0]),('wb',[0,1,5])]:
            for n in ns:missing.append(dict(src=s,dst='Backes',shots=n,head='last',model='all',reason='核标注研究许可尚未明确'))
    table(OUT/'missing.csv',missing)
    for ref in ('DINOv2','DINOv3'):matrix(mode,deltas,OUT,ref)
    display(mode,rows,deltas,OUT)
    make_gallery(root,mode,OUT)
    write_index(mode,OUT,rows,deltas,changes,used,models)
    assert len(rows)+sum(r['model']!='all' for r in missing)==8*len(keys(mode))
    for p in (OUT/'cases').glob('*.jpg'):assert p.stat().st_size<2*1024**2
    for p in OUT.glob('gaps-*.png'):assert p.stat().st_size<2*1024**2
    write(OUT/'metrics.json',dict(overall=dict(rows=len(rows),paired=len(deltas),conditions=len(keys(mode)),completed_models=len(complete))))
    log('tables verified',len(rows),len(deltas),len(changes))
if __name__=='__main__':main(Path(sys.argv[1]),sys.argv[2])
