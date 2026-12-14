from bloom_audit.base import *
import tarfile
WB=D/'wbcatt_plus/raw'
KU=D/'ku_optofil_pbc/raw'
cl=['Basophil','Eosinophil','Lymphocyte','Monocyte','Neutrophil']
def verified(file):
    ident=json.loads(Path(str(file)+'.download.json').read_text())
    digest=sha(file)
    assert ident['sha256']==digest
    print(file.name,digest)
def release():
    with tarfile.open(fileobj=io.BytesIO((WB/'pbcseg_final_v1.tar').read_bytes())) as a:
        return {Path(i.name).name:a.extractfile(i).read() for i in a if i.name.endswith(('.jpg','.png'))}
def pair(a,r):
    n=r['img_name']
    x=np.asarray(Image.open(io.BytesIO(a[n])).convert('RGB'))
    y=np.asarray(Image.open(io.BytesIO(a[n[:-4]+'_mask.png'])))
    assert x.shape==(360,360,3) and y.shape==(360,360) and y.max()<=5
    return x,y
def kufiles():
    z=zipfile.ZipFile(io.BytesIO((KU/'dataset.zip').read_bytes()))
    names={Path(n).name:n for n in z.namelist() if n.endswith('.jpg') and not n.startswith('__MACOSX')}
    return z,names
def kuimage(z,names,r):
    return Image.open(io.BytesIO(z.read(names[r['img_name']]))).convert('RGB')
