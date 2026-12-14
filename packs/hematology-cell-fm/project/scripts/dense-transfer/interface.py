from dense_transfer.features import *
import gc,zipfile,io
from PIL import Image,ImageOps
trace()
z=zipfile.ZipFile(DATA/'pcmmd/raw/PCMMD-MMDB-main.zip')
s='MMDB-main/data/detection/'
img=z.read(s+'split_1.txt').decode('utf-8-sig').splitlines()[0]
im=Image.open(io.BytesIO(z.read(s+img))).convert('RGB')
print('PCMMD source dev',im.size,torch.__version__,torch.cuda.get_device_name())
rows=[]
for name in C['backbones']:
    m=FeatureGrid(name)
    for sz in [224,448,896]:
        x=np.asarray(ImageOps.pad(im,(sz,sz),method=Image.Resampling.BICUBIC))[None].copy()
        torch.cuda.reset_peak_memory_stats()
        t=time.monotonic()
        y=m(x,[6,9,12],check=True)
        torch.cuda.synchronize()
        rows.append(dict(model=name,size=sz,tokens=y[12].shape[-1]**2,elapsed=time.monotonic()-t,peak_mb=torch.cuda.max_memory_allocated()/2**20))
        print(rows[-1])
        del y
    del m;gc.collect();torch.cuda.empty_cache()
table(OUT/'interfaces.csv',rows)
metrics(encoders=3,checks=len(rows))
