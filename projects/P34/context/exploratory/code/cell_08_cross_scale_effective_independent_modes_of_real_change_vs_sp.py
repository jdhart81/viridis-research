# Cell 8: Cross-scale effective independent modes of real change vs species richness (BBS)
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
INTRO={3131,4930,6882}; rng=np.random.default_rng(2026122803)
Y0=int(runs.Year.min()); NY=int(runs.Year.max())-Y0+1
recs=[]; rids=[]
for rid,g in h.groupby('rid'):
    rr=runs[runs.rid==rid].sort_values('Year'); yrs=rr.Year.values; obs=rr.ObsN.values
    pair=np.where((np.diff(yrs)==1)&(obs[1:]==obs[:-1]))[0]
    if len(pair)<6: continue
    O=g.pivot_table(index='AOU',columns='Year',values='odd',aggfunc='sum',fill_value=0).reindex(columns=yrs,fill_value=0)
    E=g.pivot_table(index='AOU',columns='Year',values='even',aggfunc='sum',fill_value=0).reindex(columns=yrs,fill_value=0)
    O=O[~O.index.isin(INTRO)]; E=E[~E.index.isin(INTRO)]; tot=O+E
    sel=tot.index[((tot>0).sum(axis=1)>=len(yrs)/2)]
    a=np.log1p(O.loc[sel].values.astype(float)); b=np.log1p(E.loc[sel].values.astype(float))
    Da=a[:,pair+1]-a[:,pair]; Db=b[:,pair+1]-b[:,pair]
    Da-=Da.mean(1,keepdims=True); Db-=Db.mean(1,keepdims=True)
    ri=len(rids); rids.append(rid)
    for i,aou in enumerate(sel): recs.append((aou,ri,yrs[pair+1]-Y0,Da[i],Db[i]))
rt=pd.DataFrame({'rid':rids}).merge(r[['rid','Latitude','Longitude']],on='rid',how='left')
n=len(rt); print('routes:',n,' route-species series:',len(recs))
R=6371.0; x=R*np.cos(np.radians(45))*np.radians(rt.Longitude.values); y=R*np.radians(rt.Latitude.values)
scales=[100,200,400,800,1600,3200,10**6]
lab={}
for L in scales:
    key=(np.floor(x/L).astype(int)*100003+np.floor(y/L).astype(int)); u,inv=np.unique(key,return_inverse=True); lab[L]=(inv,len(u))
dist=np.sqrt((x[:,None]-x[None,:])**2+(y[:,None]-y[None,:])**2)
dbins=[0,50,100,200,400,800,1600]; dnum=np.zeros(len(dbins)-1); dden=np.zeros(len(dbins)-1); dcnt=np.zeros(len(dbins)-1)
acc={L:{'TA':np.zeros(lab[L][1]),'TB':np.zeros(lab[L][1]),'Q':np.zeros(lab[L][1])} for L in scales}
spset={L:[set() for _ in range(lab[L][1])] for L in scales}
bysp={}
for aou,ri,py,Da,Db in recs: bysp.setdefault(aou,[]).append((ri,py,Da,Db))
t0=time.time()
yA=(np.arange(NY)+Y0)%2==0
for aou,lst in bysp.items():
    idx=np.array([l[0] for l in lst]); k=len(idx)
    XA=np.zeros((k,NY)); XB=np.zeros((k,NY)); Mk=np.zeros((k,NY))
    for j,(ri,py,Da,Db) in enumerate(lst): XA[j,py]=Da; XB[j,py]=Db; Mk[j,py]=1
    Xm=(XA+XB)/2
    G=[]
    for ys in (yA,~yA):
        cnt=Mk[:,ys]@Mk[:,ys].T
        g=(Xm[:,ys]@Xm[:,ys].T)
        d=(XA[:,ys]*XB[:,ys]).sum(1)                 # split-half diagonal
        with np.errstate(divide='ignore',invalid='ignore'): g=np.where(cnt>=3,g/np.maximum(cnt-1,1),np.nan)
        dc=np.diag(cnt); dd=np.where(dc>=3,d/np.maximum(dc-1,1),np.nan)
        g[np.arange(k),np.arange(k)]=dd; G.append(g)
    GA,GB=G; P=GA*GB; P0=np.nan_to_num(P)
    dA=np.nan_to_num(np.diag(GA)); dB=np.nan_to_num(np.diag(GB)); okd=~np.isnan(np.diag(P))
    for L in scales:
        inv,nb=lab[L]; b=inv[idx]
        np.add.at(acc[L]['TA'],b[okd],dA[okd]); np.add.at(acc[L]['TB'],b[okd],dB[okd])
        same=b[:,None]==b[None,:]
        np.add.at(acc[L]['Q'],b,(P0*same).sum(1))
        for bb in np.unique(b[okd]): spset[L][bb].add(aou)
    # distance decay of real correlation (pooled covariance over pooled sd product), off-diagonal, full-year estimate
    cntf=Mk@Mk.T; gf=np.where(cntf>=6,(Xm@Xm.T)/np.maximum(cntf-1,1),np.nan)
    df=(XA*XB).sum(1)/np.maximum(Mk.sum(1)-1,1)
    D=dist[np.ix_(idx,idx)]; iu=np.triu_indices(k,1); gg=gf[iu]; dd=D[iu]; vv=np.sqrt(np.clip(df,0,None)[iu[0]]*np.clip(df,0,None)[iu[1]])
    ok=~np.isnan(gg)
    for bi in range(len(dbins)-1):
        m=ok&(dd>=dbins[bi])&(dd<dbins[bi+1]); dnum[bi]+=gg[m].sum(); dden[bi]+=vv[m].sum(); dcnt[bi]+=m.sum()
print('time',round(time.time()-t0),'s')
rows=[]
nrt={L:np.bincount(lab[L][0],minlength=lab[L][1]) for L in scales}
for L in scales:
    A=acc[L]; S=np.array([len(s) for s in spset[L]])
    for bb in range(lab[L][1]):
        if nrt[L][bb]<3 or A['Q'][bb]<=0 or A['TA'][bb]<=0 or A['TB'][bb]<=0: continue
        rows.append((L,bb,nrt[L][bb],S[bb],A['TA'][bb]*A['TB'][bb]/A['Q'][bb]))
B=pd.DataFrame(rows,columns=['L_km','block','n_routes','S','M']); B.to_pickle(os.path.join(cache,'cross_scale_blocks.pkl'))
tab=B.groupby('L_km').agg(blocks=('M','size'),routes=('n_routes','median'),S=('S','median'),M=('M','median')).reset_index()
tab['M_per_route']=B.assign(mpr=B.M/B.n_routes).groupby('L_km').mpr.median().values
tab['M_per_route_species']=B.assign(q=B.M/(B.n_routes*B.S)).groupby('L_km').q.median().values
tab['L_km']=tab.L_km.replace(10**6,'all'); print(tab.round(3).to_string(index=False))
def slope(df,xc,yc):
    t=df.groupby('L_km').agg(x=(xc,'median'),y=(yc,'median')); return np.polyfit(np.log(t.x),np.log(t.y),1)[0]
def bootslope(xc,yc,Bn=2000):
    out=[]; grp={L:d for L,d in B.groupby('L_km')}
    for _ in range(Bn):
        d=pd.concat([g.iloc[rng.integers(0,len(g),len(g))] for g in grp.values()]); out.append(slope(d,xc,yc))
    return np.percentile(out,[2.5,97.5])
k=slope(B,'S','M'); ci=bootslope('S','M')
print(f'\nPRIMARY exponent k, modes M ~ richness S^k across scales: {k:.2f}  95% boot [{ci[0]:.2f}, {ci[1]:.2f}]')
ke=slope(B,'n_routes','M'); cie=bootslope('n_routes','M'); print(f'diagnostic, M ~ routes^e: e = {ke:.2f} [{cie[0]:.2f}, {cie[1]:.2f}]')
B2=B[B.L_km<10**6].copy(); B2['area']=B2.L_km.astype(float)**2
z=slope(B2,'area','S'); print(f'species-area slope z (S ~ area^z, blocks 100-3200 km): {z:.3f}')
print('\nreal-change correlation between route pairs by distance (pooled):')
for bi in range(len(dbins)-1): print(f'  {dbins[bi]}-{dbins[bi+1]} km: {dnum[bi]/dden[bi]:.3f}  pairs x species = {int(dcnt[bi])}')
tab.round(4).to_csv('bbs_cross_scale.csv',index=False)
