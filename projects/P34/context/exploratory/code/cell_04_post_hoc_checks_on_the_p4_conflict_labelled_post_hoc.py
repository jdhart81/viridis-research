# Cell 4: Post hoc checks on the P4 conflict (labelled post hoc)
# Exploratory analysis, 2026-12-28. Run in order; cells share files under $CS_WORKDIR/.cache.

import os, numpy as np, pandas as pd
out=os.path.join(os.environ['CS_WORKDIR'],'.cache','bbs'); sp=pd.read_pickle(os.path.join(out,'sp.pkl')); rt=pd.read_pickle(os.path.join(out,'rt.pkl'))
rng=np.random.default_rng(7)
R=rt.dropna(subset=['news_per_native_species']).copy()
ab=sp[~sp.intro].groupby('rid').meanlog.mean().rename('mean_log_abund'); R=R.merge(ab,on='rid')
rk=R[['news_per_native_species','news_route','intact_share','native_richness','mean_log_abund','Latitude']].rank()
print('Spearman matrix (post hoc):'); print(rk.corr().round(3))
def partial(y,x,ctrl):
    X=np.column_stack([np.ones(len(rk))]+[rk[c].values for c in ctrl])
    ry=rk[y].values-X@np.linalg.lstsq(X,rk[y].values,rcond=None)[0]; rx=rk[x].values-X@np.linalg.lstsq(X,rk[x].values,rcond=None)[0]
    return ry,rx
for x,ctrl in [('intact_share',['native_richness','mean_log_abund']),('native_richness',['intact_share','mean_log_abund']),('intact_share',['native_richness','mean_log_abund','Latitude'])]:
    ry,rx=partial('news_per_native_species',x,ctrl); r0=np.corrcoef(ry,rx)[0,1]; bs=[]
    for _ in range(2000):
        i=rng.integers(0,len(ry),len(ry)); bs.append(np.corrcoef(ry[i],rx[i])[0,1])
    print(f'partial rank corr news/species ~ {x} | {ctrl}: {r0:.3f} {np.round(np.percentile(bs,[2.5,97.5]),3)}')
# same test on the certainly-real part: neighbour-shared variance per species
s2=sp.dropna(subset=['Vreg']); s2=s2[~s2.intro]
v=s2.groupby('rid').agg(Vreg=('Vreg','mean'),C=('C','mean'),V=('V','mean')).merge(R[['rid','intact_share','native_richness']],on='rid')
for col in ['intact_share','native_richness']:
    for q in ['Vreg','C']:
        print(f'Spearman mean {q} per species vs {col}: {v[q].rank().corr(v[col].rank()):.3f} n={len(v)}')
