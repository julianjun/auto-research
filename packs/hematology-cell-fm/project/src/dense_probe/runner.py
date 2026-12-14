from .backbone import Frozen
from .bank import *
from .linear import fit,adapt
from .scoring import Scores
import gc

def schedule(mode):
    tasks=C['tasks'][mode]
    transfer=C['transfer'][mode]
    sources=list(dict.fromkeys(base(x) for x in tasks))
    queries=list(dict.fromkeys(sources+[x for xs in transfer.values() for x in xs]))
    return tasks,transfer,sources,queries

class Study:
    def __init__(self,name,mode):
        self.name=name;self.mode=mode
        self.folder=OUT/name
        self.folder.mkdir(exist_ok=True)
        self.model=Frozen(name)
        self.tasks,self.transfer,self.sources,self.queries=schedule(mode)
        self.kinds=list(C['layers']) if mode=='depth' else ['last']
        self.layers=tuple(sorted(set(k for kind in self.kinds for k in C['layers'][kind])))
        self.heads={};self.lr={};self.support={}
        self.shifts=[];self.geometry=[]
    def collect(self,images,ids,split):
        diag=None
        if self.mode=='depth' and split=='train':
            from .geometry import Diagnostics
            diag=Diagnostics(images,ids,self.geometry)
        bank=Banks(self.model,images,ids,self.layers if split!='val' else (12,),diag)
        if diag:table(self.folder/'geometry.csv',self.geometry)
        return bank
    def train_source(self,d):
        tic=time.time()
        images=Images(d)
        bank=self.collect(images,images.ids('train'),'train')
        valbank=self.collect(images,images.ids('val'),'val')
        if self.mode=='crop':self.make_support(bank,d)
        for ds in [s for s in self.tasks if base(s)==d]:
            masks=bank.masks(ds)
            score=Scores(images,ds,valbank.ids,bank.patch,False)
            lr=None
            for kind in self.kinds:
                cache=Batches(bank,C['layers'][kind])
                self.heads[ds,kind],lr=fit(cache,masks,ds,kind,lr,(valbank,score),self.folder)
                self.lr[ds]=lr
                del cache
                log(self.name,ds,kind,'fitted',round(time.time()-tic,2))
            del score,masks
        images.close()
    def make_support(self,bank,d):
        sets,counts=support_ids(bank.images,d)
        ids=sorted(set(i for v in sets.values() for i in v))
        x=bank.take([12],[bank.indices[i] for i in ids])
        y,_=bank.masks(d,ids)
        self.support[d]=(sets,{i:j for j,i in enumerate(ids)},x,y)
        write(self.folder/f'support-{d}.json',dict(**counts,ids=sets))
    def variants(self,dst,ds,kind):
        models={(0,k):m for k,m in self.heads[ds,kind].items()}
        if self.mode=='crop' and ds!=dst:
            sets,idx,x,y=self.support[dst]
            for seed,ids in sets.items():
                for n in C['shots']:
                    rows=[idx[i] for i in ids[:n]]
                    models[n,seed]=adapt(models[0,17],x[rows],y[rows],self.lr[ds],seed,dst=='krd')
        return models
    def evaluate(self,d):
        images=Images(d)
        if d=='krd':
            sel,_=support_ids(images,d)
            ids=sorted(set(i for v in sel.values() for i in v))
            bank=self.collect(images,ids,'support')
            self.make_support(bank,d)
            del bank
        if d=='seg' and self.mode=='depth':
            # Fixed development diagnostics also for the transfer-only target.
            from .geometry import Diagnostics
            diag=Diagnostics(images,images.ids('train'),self.geometry)
            tmp=Banks(self.model,images,sorted(diag.chosen),self.layers,diag)
            del tmp
            table(self.folder/'geometry.csv',self.geometry)
        bank=self.collect(images,images.ids('test'),'test')
        for dst in ([d]+[t for t in self.tasks if t!=d and base(t)==d]):
            score=Scores(images,dst,bank.ids,bank.patch,True)
            sources=([dst] if dst in self.tasks else [])+[s for s,targets in self.transfer.items() if dst in targets]
            for kind in self.kinds:
                heads={(ds,n,seed):m for ds in sources for (n,seed),m in self.variants(dst,ds,kind).items()}
                shifts={} if self.mode=='depth' and kind!='nobn' else None
                predictions=predict(bank,heads,C['layers'][kind],shifts)
                if shifts:
                    for (ds,_,seed),data in shifts.items():self.shifts.append(dict(src=ds,dst=dst,head=kind,seed=seed,**data))
                    table(self.folder/'bn.csv',self.shifts)
                for ds in sources:
                    shots=[0,1,5] if self.mode=='crop' and ds!=dst else [0]
                    for n in shots:
                        seeds=C['support_seeds'] if n else C['seeds']
                        token=f'{ds}-{dst}-{n}-{kind}'
                        stats=[]
                        for j,seed in enumerate(seeds):
                            z=predictions.pop((ds,n,seed))
                            assert torch.isfinite(z).all()
                            stats.append(score(z))
                            if j==0 and self.name.endswith('-B') and kind=='last':
                                np.save(self.folder/f'pred-{token}.npy',z.cpu().numpy())
                            del z
                        a=np.stack(stats)
                        assert (a>=0).all() and np.all(a[:,:,:,2]==a[:1,:,:,2])
                        np.savez(self.folder/f'stats-{token}.npz',stats=a,seeds=seeds,ids=bank.ids)
                assert not predictions
                del predictions,heads
            del score
        images.close()
        log(self.name,d,'query complete')
    def run(self):
        for d in self.sources:
            self.train_source(d)
            gc.collect();torch.cuda.empty_cache()
        for d in self.queries:
            self.evaluate(d)
            gc.collect();torch.cuda.empty_cache()
        write(self.folder/'done.json',dict(model=self.name,mode=self.mode,lr=self.lr,end=time.time()))

def worker(mode,names):
    torch.set_num_threads(3)
    for name in names:
        if (OUT/name/'done.json').is_file():continue
        log('begin',name,mode)
        study=Study(name,mode)
        torch.set_num_threads(3)
        study.run()
        del study
        gc.collect();torch.cuda.empty_cache()
        log('finished',name,mode)
