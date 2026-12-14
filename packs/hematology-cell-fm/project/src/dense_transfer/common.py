"""T022 experiment I/O. Subject-level artifacts remain in the private project."""
import os, json, hashlib, csv, time
from pathlib import Path
import numpy as np
ROOT=Path('scratch/dense-transfer/work')
OUT=Path(os.environ['RH_EXP_DIR'])
DATA=Path('/public/home/jjhe/dataset')
C=json.loads(Path('configs/dense-transfer/first.json').read_text())
def save(path,data):
    path=Path(path)
    tmp=path.with_name(path.name+f'.{os.getpid()}.tmp')
    tmp.write_text(json.dumps(data,ensure_ascii=False,allow_nan=False,default=lambda x:x.tolist() if hasattr(x,'tolist') else str(x)))
    tmp.replace(path)
def read(path):
    return json.loads(Path(path).read_text())
def table(path,rows):
    fields=list(dict.fromkeys(k for r in rows for k in r))
    with open(path,'w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(rows)
def metrics(**values):
    save(OUT/'metrics.json',{'overall':values})
def digest(p):
    with open(p,'rb') as fh:return hashlib.file_digest(fh,'sha256').hexdigest()
def trace():
    print('source SHA256', {str(p):digest(p) for d in ['src/dense_transfer','scripts/dense-transfer','configs/dense-transfer'] for p in Path(d).glob('*') if p.is_file()})
    print('settings',C,flush=True)
def key(s):
    return hashlib.sha256(str(s).encode()).hexdigest()[:16]
