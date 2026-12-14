import os,sys,subprocess,time
from dense_probe.common import *

def main(mode):
    start=time.time()
    devices=os.environ['CUDA_VISIBLE_DEVICES'].split(',')
    assert len(devices)==2 and len(set(devices))==2
    timing=OUT/'budget.json'
    used=read(timing)['used'] if timing.exists() else 0
    limit=int(os.environ['BUDGET_S'])
    assert limit<=C['wall_budget_s']
    save_meta()
    write(OUT/'sources.json',{str(p):digest(p) for p in list(CACHE.glob('*.json'))+[ROOT/'ce.so',ROOT/'pixels.so']})
    jobs=[]
    def tick():
        elapsed=(time.time()-start)+used
        write(timing,dict(used=elapsed,cap=limit,stamp=time.time(),mode=mode,devices=devices))
        return elapsed
    tick()
    for i,gpu in enumerate(devices):
        names=C['models'][i::2]
        jobs.append(subprocess.Popen([sys.executable,__file__,mode,*names],env=dict(os.environ,CUDA_VISIBLE_DEVICES=gpu)))
    stop=False
    try:
        while any(j.poll() is None for j in jobs):
            if tick()>=limit:
                stop=True;log('approved compute budget reached');break
            if any(j.poll() not in (0,None) for j in jobs):break
            time.sleep(1)
    finally:
        for job in jobs:
            if job.poll() is None:job.terminate()
        for job in jobs:job.wait()
        tick()
    complete=[name for name in C['models'] if (OUT/name/'done.json').exists()]
    log('complete',complete)
    write(OUT/'metrics.json',dict(overall=dict(completed_models=len(complete))))
    if not stop and not all(job.returncode==0 for job in jobs):sys.exit(1)
if __name__=='__main__':
    if len(sys.argv)==2:main(sys.argv[1])
    else:
        from dense_probe.runner import worker
        worker(sys.argv[1],sys.argv[2:])
