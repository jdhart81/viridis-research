# Cell 9: Sensitivity of the cross-scale exponent to the single whole-area point and to edge blocks (post hoc)
# Exploratory analysis, 2026-12-28. Run in order; cells share files under $CS_WORKDIR/.cache.

import os, numpy as np, pandas as pd
B=pd.read_pickle(os.path.join(os.environ['CS_WORKDIR'],'.cache','bbs','cross_scale_blocks.pkl')); rng=np.random.default_rng(5)
def slope(d,xc='S',yc='M',agg='median'):
    t=d.groupby('L_km').agg(x=(xc,agg),y=(yc,agg)); return np.polyfit(np.log(t.x),np.log(t.y),1)[0]
def boot(d,**kw):
    grp=[g for _,g in d.groupby('L_km')]; o=[slope(pd.concat([g.iloc[rng.integers(0,len(g),len(g))] for g in grp]),**kw) for _ in range(2000)]
    return np.round(np.percentile(o,[2.5,97.5]),2)
print('all seven scales (as planned):',round(slope(B),2),boot(B))
B6=B[B.L_km<10**6]; print('without the single whole-area point:',round(slope(B6),2),boot(B6))
print('  same, block means instead of medians:',round(slope(B6,agg='mean'),2),boot(B6,agg='mean'))
big=B6[B6.n_routes>=B6.groupby('L_km').n_routes.transform('median')]
print('  same, only blocks with at least the median number of routes (drops edge blocks):',round(slope(big),2),boot(big))
# within one scale: do richer blocks of the same size hold more modes, at equal survey effort?
for L in [200,400,800]:
    d=B[B.L_km==L]; X=np.column_stack([np.ones(len(d)),np.log(d.S),np.log(d.n_routes)]); b=np.linalg.lstsq(X,np.log(d.M),rcond=None)[0]
    bs=[]
    for _ in range(2000):
        i=rng.integers(0,len(d),len(d)); bs.append(np.linalg.lstsq(X[i],np.log(d.M.values[i]),rcond=None)[0][1])
    print(f'within {L} km blocks (n={len(d)}): log M on log S holding routes fixed: {b[1]:.2f} {np.round(np.percentile(bs,[2.5,97.5]),2)}; on log routes: {b[2]:.2f}')
print((B.groupby('L_km').apply(lambda d: (d.M/d.S).median())).round(3).to_dict())
