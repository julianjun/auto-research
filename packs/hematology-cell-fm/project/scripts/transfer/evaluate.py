from transfer.results import *

if __name__=='__main__':
    logconfig()
    with ProcessPoolExecutor(4) as pool:results=list(pool.map(compare5,C['external']))
    for j,name in enumerate(['classification','classification-deltas','switch','subtypes']):
        table(OUT/(name+'.csv'),[x for part in results for x in part[j]])
    metrics(**{x['dataset']+'_bloom_f1':x['f1'] for part in results for x in part[0] if x['primary'] and x['model']=='bloom'})

