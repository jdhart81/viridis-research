# Cell 24: Run the declared no-cheap-substitute test on the bird survey: share of real change predictable from own past, neighbours and region
# Exploratory analysis, 2026-12-28. Run in order; cells share files under $CS_WORKDIR/.cache.

import os, numpy as np, pandas as pd, warnings; warnings.filterwarnings('ignore')
W=os.environ['CS_WORKDIR']; C=os.path.join(W,'.cache','bbs')
h=pd.read_pickle(os.path.join(C,'half.pkl')); h=h[(h.RPID==101)&~h.AOU.isin([3131,4930,6882])]
w=pd.read_csv(os.path.join(C,'Weather.csv'),encoding='latin-1',usecols=['RouteDataID','ObsN','RunType'])
h=h.merge(w[w.RunType==1][['RouteDataID','ObsN']],on='RouteDataID'); h['rid']=h.CountryNum.astype(np.int64)*100000+h.StateNum*1000+h.Route
r=pd.read_csv(os.path.join(C,'Routes.csv'),encoding='latin-1'); r['rid']=r.CountryNum.astype(np.int64)*100000+r.StateNum*1000+r.Route; r=r.dropna(subset=['Latitude','Longitude','BCR']).set_index('rid')
ry=h[['rid','Year','ObsN']].drop_duplicates(['rid','Year']); ny=ry.groupby('rid').Year.nunique(); keep=ny.index[(ny>=10)&ny.index.isin(r.index)]
h=h[h.rid.isin(keep)]; ry=ry[ry.rid.isin(keep)]; print('routes',len(keep),'route-years',len(ry),flush=True)
# full route-year x species grid for species present in >= half of the route's years
pres=h.groupby(['rid','AOU']).Year.nunique().rename('npres').reset_index(); pres['ny']=pres.rid.map(ny); ser=pres[pres.npres>=0.5*pres.ny][['rid','AOU']]
g=ser.merge(ry,on='rid').merge(h[['rid','AOU','Year','odd','even']],on=['rid','AOU','Year'],how='left').fillna({'odd':0,'even':0}).sort_values(['rid','AOU','Year']).reset_index(drop=True)
g['LA']=np.log(g.odd+1); g['LB']=np.log(g.even+1); g['LT']=np.log(g.odd+g.even+1)
k=['rid','AOU']; nx=g.groupby(k).shift(-1); pv=g.groupby(k).shift(1)
ok=(nx.Year==g.Year+1)&(nx.ObsN==g.ObsN)
for c in 'ABT': g['d'+c]=np.where(ok,nx['L'+c]-g['L'+c],np.nan)
okp=(pv.Year==g.Year-1)
for c in 'AB':
    g['lag'+c]=np.where(okp,g['L'+c]-pv['L'+c],0.0)
    cs=g.groupby(k)['L'+c].cumsum(); n=g.groupby(k).cumcount()+1; g['dev'+c]=g['L'+c]-cs/n
d=g[ok].copy(); npair=d.groupby(k).size().rename('np'); d=d.join(npair,on=k); d=d[d.np>=8]
print('series',d.groupby(k).ngroups,'rows',len(d),flush=True)
# neighbours within 100 km
from scipy.spatial import cKDTree
ids=np.array(sorted(d.rid.unique())); la=np.radians(r.loc[ids,'Latitude'].values); lo=np.radians(r.loc[ids,'Longitude'].values)
xyz=np.c_[np.cos(la)*np.cos(lo),np.cos(la)*np.sin(lo),np.sin(la)]*6371; pr=cKDTree(xyz).query_pairs(100,output_type='ndarray')
NB=pd.DataFrame({'rid':np.r_[ids[pr[:,0]],ids[pr[:,1]]],'nb':np.r_[ids[pr[:,1]],ids[pr[:,0]]]}); print('neighbour links',len(NB),'median per route',NB.groupby('rid').size().median(),flush=True)
base=d[['rid','AOU','Year','dT']]
m=base[['rid','AOU','Year']].merge(NB,on='rid').merge(base.rename(columns={'rid':'nb','dT':'nd'}),on=['nb','AOU','Year'])
nbm=m.groupby(['rid','AOU','Year']).nd.mean().rename('nbr'); del m
d=d.join(nbm,on=['rid','AOU','Year']); d['has_nbr']=d.nbr.notna().astype(float); d['nbr']=d.nbr.fillna(0)
d['BCR']=d.rid.map(r.BCR); bs=d.groupby(['BCR','AOU','Year']).dT.agg(['sum','count']); d=d.join(bs,on=['BCR','AOU','Year'])
d['reg']=np.where(d['count']>1,(d['sum']-d.dT)/(d['count']-1).clip(lower=1),0.0); d['has_reg']=(d['count']>1).astype(float)
print('rows with a neighbour value',round(d.has_nbr.mean(),3),'| with a region value',round(d.has_reg.mean(),3),flush=True)
# stack both roles: target half A with own-past from B, and the reverse
def role(t,o): return pd.DataFrame(dict(rid=d.rid.values,AOU=d.AOU.values,Year=d.Year.values,y=d['d'+t].values,yo=d['d'+o].values,lag=d['lag'+o].values,dev=d['dev'+o].values,nbr=d.nbr.values,reg=d.reg.values))
Z=pd.concat([role('A','B'),role('B','A')],ignore_index=True); Z['fold']=Z.Year%2
sets={'all four':['lag','dev','nbr','reg'],'own last change':['lag'],'own distance from average':['dev'],'neighbours within 100 km':['nbr'],'rest of region':['reg'],'own past (both)':['lag','dev'],'elsewhere (both)':['nbr','reg']}
def fit(X,y): return np.linalg.lstsq(np.c_[np.ones(len(X)),X],y,rcond=None)[0]
def predict(cols,per_species=True):
    p=np.zeros(len(Z))
    for f in (0,1):
        tr=Z.fold.values!=f; te=~tr; X=Z[cols].values; y=Z.y.values
        b=fit(X[tr],y[tr]); p[te]=np.c_[np.ones(te.sum()),X[te]]@b
        if per_species:
            cnt=Z[tr].groupby('AOU').size(); big=cnt.index[cnt>=2000]
            for a,idx in Z[Z.AOU.isin(big)].groupby('AOU').indices.items():
                itr=idx[tr[idx]]; ite=idx[te[idx]]
                if len(ite): p[ite]=np.c_[np.ones(len(ite)),X[ite]]@fit(X[itr],y[itr])
    return p
ym=Z.y.mean(); yom=Z.yo.mean(); Z['den']=(Z.y-ym)*(Z.yo-yom); rng=np.random.default_rng(20261228)
nsp=d.groupby('rid').AOU.nunique(); Z['rich']=Z.rid.map(nsp); t3=nsp.quantile([1/3,2/3]).values
def share(p,mask=None):
    num=(p-p.mean())*(Z.y.values-ym); T=pd.DataFrame({'rid':Z.rid.values,'num':num,'den':Z.den.values})
    if mask is not None: T=T[mask]
    S=T.groupby('rid').sum(); R=S.num.sum()/S.den.sum(); n=len(S); bs=[]
    for _ in range(500):
        i=rng.integers(0,n,n); bs.append(S.num.values[i].sum()/S.den.values[i].sum())
    lo,hi=np.percentile(bs,[2.5,97.5]); return R,lo,hi,n
print('real share of all change (covariance of halves / variance of one half):',round(Z.den.sum()/((Z.y-ym)**2).sum(),3))
res=[]
for name,cols in sets.items():
    p=predict(cols); R,lo,hi,n=share(p); res.append(dict(substitutes=name,coefficients='per species',substitutable_share=R,lo=lo,hi=hi,not_substitutable=1-R,routes=n)); print(f'{name}: R={R:.3f} [{lo:.3f}, {hi:.3f}]  U={1-R:.3f} [{1-hi:.3f}, {1-lo:.3f}]',flush=True)
    if name=='all four':
        pall=p
        for lab,mk in [('poorest third',Z.rich<=t3[0]),('middle third',(Z.rich>t3[0])&(Z.rich<=t3[1])),('richest third',Z.rich>t3[1])]:
            R,lo,hi,n=share(p,mk.values); res.append(dict(substitutes='all four, '+lab,coefficients='per species',substitutable_share=R,lo=lo,hi=hi,not_substitutable=1-R,routes=n)); print(f'   {lab}: U={1-R:.3f} [{1-hi:.3f}, {1-lo:.3f}] routes {n}')
p=predict(sets['all four'],False); R,lo,hi,n=share(p); res.append(dict(substitutes='all four',coefficients='pooled',substitutable_share=R,lo=lo,hi=hi,not_substitutable=1-R,routes=n)); print(f'all four, pooled coefficients: U={1-R:.3f} [{1-hi:.3f}, {1-lo:.3f}]')
print('richness thirds cut points',t3,'| species fitted separately',int((Z.groupby("AOU").size()>=4000).sum()))
pd.DataFrame(res).round(4).to_csv('bbs_no_cheap_substitute.csv',index=False); print(os.path.abspath('bbs_no_cheap_substitute.csv'))
