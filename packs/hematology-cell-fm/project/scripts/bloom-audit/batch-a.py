from bloom_audit.blind import *
note()
m=load('source.json');z=arch()
items=sorted([m['rows'][i] for p in m['pat'] if p['fold']==0 for i in p['idx']],key=lambda r:key('review'+r['digest']))
used=set();pairs=[]
def readimg(r):return np.asarray(Image.open(io.BytesIO(z.read(r['name']))).convert('RGB'))
for op,d in [('low',.25),('high',-.5),('sham',0),('natural',None)]:
    s=next(r for r in items if r['p'] not in used and r['color'] is not None and max(r['size'])<=400)
    used.add(s['p'])
    x=readimg(s);a=x.astype('uint16')*257
    if d is None:
        b=next(r for r in items if r['p']==s['p'] and r['size']==s['size'] and r!=s)
        v=readimg(b).astype('uint16')*257
    else:
        l=lin[x];u,w=m['axes']['0']['delta']
        t=l*np.exp(np.array([u,0,w])*d);t*=((l@lum)/np.clip(t@lum,1e-9,None))[:,:,None]
        t=np.clip(t,0,1);v=np.rint(65535*np.where(t<=.0031308,12.92*t,1.055*t**(1/2.4)-.055)).astype('uint16')
        if d==0:v=a.copy()
    pairs.append((a,v,dict(kind='field',op=op,id=key(s['name']),other=key(b['name']) if d is None else '')))
a=release();axes=load('axes.json')
meta={r['id']:r for r in load('morph.json') if r['split']=='val'}
val=sorted([r for r in load('cell.json') if r['id'] in meta],key=lambda r:key('review'+r['id']))
for kind,options in [('stain',['p','mm','zero','natural']),('scale',['small','large','sham','natural'])]:
    for op in options:
        for r in val:
            if r['id'] in used:continue
            t=meta[r['id']]
            if kind=='stain' and t['label'] not in axes['ab']:continue
            if kind=='scale' and len(t.get('safe',[]))<2:continue
            x,y=pair(a,r);b=None
            if op=='natural':
                b=next(v for v in val if v!=r and v['id'] not in used and v['label']==r['label'])
                z=pair(a,b)[0];used.add(b['id'])
            else:
                edits=scale_set(x,y,t) if kind=='scale' else stain_set(x,t,axes)[0]
                if op not in edits:continue
                z=edits[op]
            used.add(r['id']);pairs.append((x,z,dict(kind=kind,op=op,id=r['id'],other=b['id'] if b else '')));break
        else:print('not available',kind,op)
deliver('A',pairs)
metrics(pairs=len(pairs))
