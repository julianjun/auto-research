from dense_transfer.study import *
from dense_transfer.geometry import *
from zipfile import ZipFile
from concurrent.futures import ThreadPoolExecutor
import unicodedata
setup()
z=ZipFile(DATA/'pcmmd/raw/PCMMD-MMDB-main.zip')
paths={unicodedata.normalize('NFC',k):k for k in z.namelist()}
det=(ROOT/'ydata').resolve()
for split in ['pt','pv']:
    for p in ['images','labels']:(det/p/split).mkdir(parents=True,exist_ok=True)
def convert(i):
    r=R[i];w,h=r['w'],r['h'];s=r['split']
    b=z.read(paths[r['path']]);assert hashlib.sha256(b).hexdigest()==r['sha256']
    (det/'images'/s/f'f{i}.jpg').write_bytes(b)
    lines=[]
    for g in r['gt']:
        x,y,u,v=g['box']
        vals=[(u+x)/2/w,(v+y)/2/h,(u-x)/w,(v-y)/h]
        lines.append('0 '+' '.join(str(f) for f in vals))
    (det/'labels'/s/f'f{i}.txt').write_text('\n'.join(lines)+'\n')
with ThreadPoolExecutor(10) as pool:list(pool.map(convert,fi('ptpv')))
(det/'cells.yaml').write_text(f'path: {det}\ntrain: images/pt\nval: images/pv\nnames: [plasma]\n')
print('yolo',len(fi('ptpv')))
nnroot=ROOT/'nnUNet_raw'/'Dataset122_Plasma'
for p in ['imagesTr','labelsTr']:(nnroot/p).mkdir(parents=True,exist_ok=True)
arr=np.load(ROOT/'cells.npy')
def export(i):
    a=arr[i]
    for k in range(3):assert cv2.imwrite(str(nnroot/'imagesTr'/f'c{i}_000{k}.png'),a[:,:,k])
    assert cv2.imwrite(str(nnroot/'labelsTr'/f'c{i}.png'),a[:,:,3])
# Fit the planner only on the source training data. Development is not used in the timing test.
with ThreadPoolExecutor(12) as pool:list(pool.map(export,ci('pt')))
save(nnroot/'dataset.json',dict(channel_names={'0':'R','1':'G','2':'B'},labels={'background':0,'plasma':1},numTraining=len(ci('pt')),file_ending='.png',overwrite_image_reader_writer='NaturalImage2DIO'))
metrics(yolo_train=len(fi('pt')),yolo_dev=len(fi('pv')),nnunet_train=len(ci('pt')))
