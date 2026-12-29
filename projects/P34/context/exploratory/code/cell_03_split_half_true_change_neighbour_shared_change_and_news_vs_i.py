# Cell 3: Split-half true-change, neighbour-shared change, and news-vs-intactness on BBS routes
# Exploratory analysis, 2026-12-28. Run in order; cells share files under $CS_WORKDIR/.cache.

import os, numpy as np, pandas as pd, time
cache=os.path.join(os.environ['CS_WORKDIR'],'.cache','bbs')
half=pd.read_pickle(os.path.join(cache,'half.pkl'))
w=pd.read_csv(os.path.join(cache,'Weather.csv'),encoding='latin-1')
r=pd.read_csv(os.path.join(cache,'Routes.csv'),encoding='latin-1')
w=w[(w.RunType==1)&(w.RPID==101)][['RouteDataID','ObsN']]
h=half[half.RPID==101].merge(w,on='RouteDataID',how='inner')
h['rid']=h.CountryNum*100000+h.StateNum*1000+h.Route
r['rid']=r.CountryNum*100000+r.StateNum*1000+r.Route
runs=h.drop_duplicates(['rid','Year'])[['rid','Year','ObsN']]
ny=runs.groupby('rid').Year.nunique(); keep=ny[ny>=20].index
print('route-years (RunType 1, RPID 101, with 50-stop data):',len(runs),'routes:',runs.rid.nunique(),'routes with >=20 yrs:',len(keep))
h=h[h.rid.isin(keep)]; runs=runs[runs.rid.isin(keep)]
INTRO={3131,4930,6882}
rng=np.random.default_rng(20261228)
rows=[]; route_rows=[]; mser={}   # mser[aou] -> list of (rid, years, m)
t0=time.time()
for rid,g in h.groupby('rid'):
    rr=runs[runs.rid==rid].sort_values('Year'); yrs=rr.Year.values; obs=rr.ObsN.values
    pair=np.where((np.diff(yrs)==1)&(obs[1:]==obs[:-1]))[0]
    if len(pair)<10: continue
    O=g.pivot_table(index='AOU',columns='Year',values='odd',aggfunc='sum',fill_value=0).reindex(columns=yrs,fill_value=0)
    E=g.pivot_table(index='AOU',columns='Year',values='even',aggfunc='sum',fill_value=0).reindex(columns=yrs,fill_value=0)
    tot=(O+E)
    present=((tot>0).sum(axis=1)>=len(yrs)/2)
    intro_share=tot[tot.index.isin(INTRO)].values.sum()/tot.values.sum()
    native_rich=((tot[~tot.index.isin(INTRO)]>0).sum(axis=0)).mean()
    sel=present[present].index
    a=np.log1p(O.loc[sel].values.astype(float)); b=np.log1p(E.loc[sel].values.astype(float))
    Da=a[:,pair+1]-a[:,pair]; Db=b[:,pair+1]-b[:,pair]
    C=((Da-Da.mean(1,keepdims=True))*(Db-Db.mean(1,keepdims=True))).sum(1)/(len(pair)-1)
    Va=Da.var(1,ddof=1); Vb=Db.var(1,ddof=1); V=(Va+Vb)/2
    # method check: break the pairing of the two halves in time
    perm=rng.permutation(len(pair)); Dbs=Db[:,perm]
    Cs=((Da-Da.mean(1,keepdims=True))*(Dbs-Dbs.mean(1,keepdims=True))).sum(1)/(len(pair)-1)
    m=(Da+Db)/2; py=yrs[pair+1]
    N=V-C
    news=np.where(N>0,0.5*np.log2(1+np.clip(C,0,None)/np.where(N>0,N,np.nan)),np.nan)
    for i,aou in enumerate(sel):
        rows.append((rid,aou,C[i],V[i],Cs[i],news[i],np.log1p(tot.loc[aou].values).mean(),aou in INTRO))
        mser.setdefault(aou,[]).append((rid,py,m[i]))
    nat=np.array([x not in INTRO for x in sel])
    route_rows.append((rid,len(yrs),len(pair),len(sel),np.nanmean(news[nat]) if nat.any() else np.nan,np.nansum(news),1-intro_share,native_rich))
sp=pd.DataFrame(rows,columns=['rid','aou','C','V','Cshuf','news','meanlog','intro'])
rt=pd.DataFrame(route_rows,columns=['rid','n_years','n_pairs','n_species','news_per_native_species','news_route','intact_share','native_richness']).merge(r[['rid','Latitude','Longitude','BCR']],on='rid',how='left')
print('routes analysed:',len(rt),'route-species series:',len(sp),'time',round(time.time()-t0),'s')
print('median pairs per route:',rt.n_pairs.median(),'median species per route:',rt.n_species.median())
# neighbour-shared change
lat=np.radians(rt.Latitude.values); lon=np.radians(rt.Longitude.values)
dlat=lat[:,None]-lat[None,:]; dlon=lon[:,None]-lon[None,:]
dist=2*6371*np.arcsin(np.sqrt(np.sin(dlat/2)**2+np.cos(lat)[:,None]*np.cos(lat)[None,:]*np.sin(dlon/2)**2))
ridx={x:i for i,x in enumerate(rt.rid.values)}; Y0=int(runs.Year.min()); NY=int(runs.Year.max())-Y0+1
vreg={}
for aou,lst in mser.items():
    if len(lst)<4: continue
    M=np.full((len(rt),NY),np.nan)
    for rid,py,m in lst: M[ridx[rid],py-Y0]=m
    has=~np.isnan(M).all(1)
    for rid,py,m in lst:
        i=ridx[rid]; nb=np.where((dist[i]<=200)&has)[0]; nb=nb[nb!=i]
        if len(nb)<3: continue
        sub=M[nb][:,py-Y0]; cnt=(~np.isnan(sub)).sum(0); ok=cnt>=3
        if ok.sum()<8: continue
        z=np.nanmean(sub[:,ok],0); mm=m[ok]
        vz=z.var(ddof=1)
        if vz<=0: continue
        cz=np.cov(mm,z)[0,1]
        vreg[(rid,aou)]=(cz**2/vz, cz, ok.sum())
sp['Vreg']=[vreg.get((a,b),(np.nan,))[0] for a,b in zip(sp.rid,sp.aou)]
sp['cz']=[vreg.get((a,b),(np.nan,np.nan))[1] for a,b in zip(sp.rid,sp.aou)]
out=os.path.join(os.environ['CS_WORKDIR'],'.cache','bbs'); sp.to_pickle(os.path.join(out,'sp.pkl')); rt.to_pickle(os.path.join(out,'rt.pkl'))
def boot(fn,ids,B=1000):
    u=np.unique(ids); v=[]
    for _ in range(B):
        s=rng.choice(u,len(u)); v.append(fn(s))
    return np.percentile(v,[2.5,97.5])
g=sp.groupby('rid').agg(C=('C','sum'),V=('V','sum'),Cs=('Cshuf','sum'))
f=lambda s: g.C.reindex(s).sum()/g.V.reindex(s).sum()
print('\nP1 replicated share of year-to-year change, sum C / sum V:',round(g.C.sum()/g.V.sum(),4),'95% boot over routes',np.round(boot(f,g.index.values),4))
fs=lambda s: g.Cs.reindex(s).sum()/g.V.reindex(s).sum()
print('   method check, halves unpaired in time:',round(g.Cs.sum()/g.V.sum(),4),np.round(boot(fs,g.index.values),4))
print('   share of route-species with C>0:',round((sp.C>0).mean(),3),' mean C',round(sp.C.mean(),5),' mean V',round(sp.V.mean(),5))
s2=sp.dropna(subset=['Vreg']); g2=s2.groupby('rid').agg(C=('C','sum'),V=('V','sum'),R=('Vreg','sum'))
print('\nneighbour subset: route-species',len(s2),'routes',g2.shape[0])
f1=lambda s: g2.R.reindex(s).sum()/g2.V.reindex(s).sum(); f2=lambda s: g2.R.reindex(s).sum()/g2.C.reindex(s).sum()
print('lower limit, neighbour-shared share of change, sum Vreg / sum V:',round(g2.R.sum()/g2.V.sum(),4),np.round(boot(f1,g2.index.values),4))
print('P3 pooled local-only share, 1 - sum Vreg / sum C:',round(1-g2.R.sum()/g2.C.sum(),4),'CI',np.round(1-boot(f2,g2.index.values)[::-1],4))
s3=s2[s2.C>0]; lo=1-np.clip(s3.Vreg/s3.C,0,1)
print('P3 median local-only share over route-species with C>0:',round(lo.median(),3),'IQR',np.round(lo.quantile([.25,.75]).values,3),'n',len(s3))
print('   share of route-species whose change is positively tied to neighbours (cz>0):',round((s2.cz>0).mean(),3))
def spear(x,y): return pd.Series(x).rank().corr(pd.Series(y).rank())
rt2=rt.dropna(subset=['news_per_native_species'])
for col in ['intact_share','native_richness']:
    x=rt2.news_per_native_species.values; y=rt2[col].values; rho=spear(x,y)
    bs=[]
    for _ in range(2000):
        i=rng.integers(0,len(x),len(x)); bs.append(spear(x[i],y[i]))
    print(f'P4 Spearman news per native species vs {col}: {rho:.3f} 95% boot {np.round(np.percentile(bs,[2.5,97.5]),3)} n={len(x)}')
print('\nnews per native species-year (bits): median',round(rt2.news_per_native_species.median(),4),'IQR',np.round(rt2.news_per_native_species.quantile([.25,.75]).values,4))
print('route news rate, upper limit (bits/yr): median',round(rt2.news_route.median(),2),'IQR',np.round(rt2.news_route.quantile([.25,.75]).values,2))
print('intact_share: median',round(rt.intact_share.median(),3),'5th pct',round(rt.intact_share.quantile(.05),3),' native richness median',round(rt.native_richness.median(),1))
q=pd.qcut(rt2.intact_share,5,duplicates='drop'); print(rt2.groupby(q,observed=True).news_per_native_species.agg(['median','count']).round(4))
q=pd.qcut(rt2.native_richness,5); print(rt2.groupby(q,observed=True).news_per_native_species.agg(['median','count']).round(4))
rt.round(5).to_csv('bbs_route_news.csv',index=False)
