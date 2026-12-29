# Cell 6: Holdout test: route-total cross-validated real news vs native richness (BBS routes with 10-19 years)
# Exploratory analysis, 2026-12-28. Run in order; cells share files under $CS_WORKDIR/.cache.

import os, numpy as np, pandas as pd, time
cache=os.path.join(os.environ['CS_WORKDIR'],'.cache','bbs')
half=pd.read_pickle(os.path.join(cache,'half.pkl'))
w=pd.read_csv(os.path.join(cache,'Weather.csv'),encoding='latin-1'); r=pd.read_csv(os.path.join(cache,'Routes.csv'),encoding='latin-1')
w=w[(w.RunType==1)&(w.RPID==101)][['RouteDataID','ObsN']]
h=half[half.RPID==101].merge(w,on='RouteDataID',how='inner'); del half
h['rid']=h.CountryNum*100000+h.StateNum*1000+h.Route; r['rid']=r.CountryNum*100000+r.StateNum*1000+r.Route
runs=h.drop_duplicates(['rid','Year'])[['rid','Year','ObsN']]
ny=runs.groupby('rid').Year.nunique(); keep=ny[ny>=10].index
h=h[h.rid.isin(keep)]; runs=runs[runs.rid.isin(keep)]
INTRO={3131,4930,6882}; rng=np.random.default_rng(2026122802)
series=[]; info=[]
for rid,g in h.groupby('rid'):
    rr=runs[runs.rid==rid].sort_values('Year'); yrs=rr.Year.values; obs=rr.ObsN.values
    pair=np.where((np.diff(yrs)==1)&(obs[1:]==obs[:-1]))[0]
    minp = 6 if len(yrs)<20 else 10
    if len(pair)<minp: continue
    O=g.pivot_table(index='AOU',columns='Year',values='odd',aggfunc='sum',fill_value=0).reindex(columns=yrs,fill_value=0)
    E=g.pivot_table(index='AOU',columns='Year',values='even',aggfunc='sum',fill_value=0).reindex(columns=yrs,fill_value=0)
    O=O[~O.index.isin(INTRO)]; E=E[~E.index.isin(INTRO)]; tot=O+E
    sel=tot.index[((tot>0).sum(axis=1)>=len(yrs)/2)]
    a=np.log1p(O.loc[sel].values.astype(float)); b=np.log1p(E.loc[sel].values.astype(float))
    Da=a[:,pair+1]-a[:,pair]; Db=b[:,pair+1]-b[:,pair]
    C=((Da-Da.mean(1,keepdims=True))*(Db-Db.mean(1,keepdims=True))).sum(1)/(len(pair)-1)
    series.append((rid,yrs[pair+1],list(sel),(Da+Db)/2,C))
    info.append((rid,len(yrs),len(pair),len(sel),((tot>0).sum(axis=0)).mean()))
inf=pd.DataFrame(info,columns=['rid','n_years','n_pairs','n_species','native_richness']).merge(r[['rid','Latitude','Longitude']],on='rid')
inf['holdout']=inf.n_years<20
print('routes with usable series:',len(inf),' holdout (10-19 yrs):',int(inf.holdout.sum()))
order={x:i for i,x in enumerate(inf.rid.values)}
lat=np.radians(inf.Latitude.values); lon=np.radians(inf.Longitude.values)
Y0=int(runs.Year.min()); NY=int(runs.Year.max())-Y0+1
bysp={}
for rid,py,sel,m,C in series:
    for i,aou in enumerate(sel): bysp.setdefault(aou,[]).append((rid,py,m[i],C[i]))
def nbrs(i):
    d=2*6371*np.arcsin(np.sqrt(np.sin((lat-lat[i])/2)**2+np.cos(lat[i])*np.cos(lat)*np.sin((lon-lon[i])/2)**2))
    x=np.where(d<=200)[0]; return x[x!=i]
NB={i:nbrs(i) for i in np.where(inf.holdout.values)[0]}
rec=[]
for aou,lst in bysp.items():
    M=np.full((len(inf),NY),np.nan)
    for rid,py,m,C in lst: M[order[rid],py-Y0]=m
    has=~np.isnan(M).all(1)
    for rid,py,m,C in lst:
        i=order[rid]
        if i not in NB: continue
        nb=NB[i]; nb=nb[has[nb]]
        if len(nb)<3: rec.append((rid,aou,np.nan,C,0)); continue
        sub=M[nb][:,py-Y0]; ok=(~np.isnan(sub)).sum(0)>=3
        if ok.sum()<6: rec.append((rid,aou,np.nan,C,int(ok.sum()))); continue
        z=np.nanmean(sub[:,ok],0); mm=m[ok]; vz=z.var(ddof=1)
        if vz<=0: rec.append((rid,aou,np.nan,C,int(ok.sum()))); continue
        A=np.arange(len(z))%2==0; B=~A
        if A.sum()<3 or B.sum()<3: rec.append((rid,aou,np.nan,C,int(ok.sum()))); continue
        cA=np.cov(mm[A],z[A])[0,1]; cB=np.cov(mm[B],z[B])[0,1]
        rec.append((rid,aou,cA*cB/vz,C,int(ok.sum())))
sp=pd.DataFrame(rec,columns=['rid','aou','Rcv','C','nz'])
sp.to_pickle(os.path.join(cache,'holdout_sp.pkl'))
print('holdout route-species series:',len(sp),' with neighbour estimate:',int(sp.Rcv.notna().sum()))
g=sp.groupby('rid').agg(R=('Rcv',lambda x: x.sum(min_count=1)),nR=('Rcv','count'),Csum=('C','sum'),nsp=('C','size')).reset_index().merge(inf,on='rid')
g=g[g.nR>=5].copy(); g['R_per_species']=g.R/g.nR
print('holdout routes in the primary test:',len(g),' median pairs',g.n_pairs.median(),' median native richness',round(g.native_richness.median(),1),' median species with estimate',g.nR.median())
def spear(x,y): return pd.Series(x).rank().corr(pd.Series(y).rank())
def bootrho(x,y,B=2000):
    x=np.asarray(x); y=np.asarray(y); v=[]
    for _ in range(B):
        i=rng.integers(0,len(x),len(x)); v.append(spear(x[i],y[i]))
    return np.percentile(v,[2.5,97.5])
tot=g.R.sum(); bs=[g.R.values[rng.integers(0,len(g),len(g))].sum() for _ in range(2000)]
print('\nsignal check: pooled sum of R',round(tot,3),'95% boot',np.round(np.percentile(bs,[2.5,97.5]),3),' share of routes with R>0:',round((g.R>0).mean(),3))
rho=spear(g.R,g.native_richness); ci=bootrho(g.R,g.native_richness)
print(f'\nPRIMARY Spearman route-total real news R vs native richness: {rho:.3f}  95% boot [{ci[0]:.3f}, {ci[1]:.3f}]  n={len(g)}')
rk=g[['R','native_richness','n_pairs','Latitude','Csum','R_per_species']].rank()
X=np.column_stack([np.ones(len(rk)),rk.n_pairs,rk.Latitude])
res=lambda c: rk[c].values-X@np.linalg.lstsq(X,rk[c].values,rcond=None)[0]
ry,rx=res('R'),res('native_richness'); bsr=[]
for _ in range(2000):
    i=rng.integers(0,len(ry),len(ry)); bsr.append(np.corrcoef(ry[i],rx[i])[0,1])
print(f'secondary, after removing year-pairs and latitude: {np.corrcoef(ry,rx)[0,1]:.3f} {np.round(np.percentile(bsr,[2.5,97.5]),3)}')
print(f'secondary, split-half total (upper limit) vs richness: {spear(g.Csum,g.native_richness):.3f} {np.round(bootrho(g.Csum,g.native_richness),3)}')
print(f'secondary, R per species vs richness: {spear(g.R_per_species,g.native_richness):.3f} {np.round(bootrho(g.R_per_species,g.native_richness),3)}')
q=pd.qcut(g.native_richness,5); print(g.groupby(q,observed=True).agg(median_R=('R','median'),mean_R=('R','mean'),mean_R_per_species=('R_per_species','mean'),routes=('R','size')).round(4))
g[['rid','n_years','n_pairs','native_richness','nR','R','R_per_species','Csum','Latitude','Longitude']].round(5).to_csv('bbs_holdout_route_news.csv',index=False)
