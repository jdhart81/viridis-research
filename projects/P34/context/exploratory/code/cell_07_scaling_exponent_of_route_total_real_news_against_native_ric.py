# Cell 7: Scaling exponent of route-total real news against native richness in the holdout (post hoc)
# Exploratory analysis, 2026-12-28. Run in order; cells share files under $CS_WORKDIR/.cache.

import os, numpy as np, pandas as pd
g=pd.read_csv(os.path.join(os.environ['CS_WORKDIR'],'results','bbs_holdout_route_news.csv'))
rng=np.random.default_rng(11)
def expo(d,nb=10):
    q=pd.qcut(d.native_richness,nb,duplicates='drop')
    b=d.groupby(q,observed=True).agg(S=('native_richness','mean'),R=('R','mean'))
    b=b[b.R>0]
    return np.polyfit(np.log(b.S),np.log(b.R),1)[0], b
k,b=expo(g); bs=[expo(g.iloc[rng.integers(0,len(g),len(g))])[0] for _ in range(2000)]
ci=np.percentile(bs,[2.5,97.5])
print('routes',len(g),' richness range of bin means',round(b.S.min(),1),'to',round(b.S.max(),1))
print(f'exponent k in news ~ richness^k: {k:.3f}  95% boot [{ci[0]:.3f}, {ci[1]:.3f}]')
print(f'doubling richness multiplies total real news by {2**k:.3f}  [{2**ci[0]:.3f}, {2**ci[1]:.3f}]')
print(f'tenfold richness: {10**k:.2f}  [{10**ci[0]:.2f}, {10**ci[1]:.2f}]')
print(b.round(3).to_string())
