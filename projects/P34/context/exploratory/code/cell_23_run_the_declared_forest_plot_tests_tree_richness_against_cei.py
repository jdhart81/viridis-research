# Cell 23: Run the declared forest-plot tests: tree richness against ceiling, plant growth and daytime temperature within neighbouring pairs
# Exploratory analysis, 2026-12-28. Run in order; cells share files under $CS_WORKDIR/.cache.

import os, json, numpy as np, pandas as pd
W=os.environ['CS_WORKDIR']; F=os.path.join(W,'.cache','fia'); plots=pd.read_pickle(os.path.join(F,'plots.pkl')); pairs=pd.read_csv(os.path.join(F,'pairs.csv'))
print('eligible plots by state',plots.state.value_counts().to_dict(),'| pairs',pairs.state.value_counts().to_dict(),'| median km',pairs.km.median())
kB=1.380649e-23; rows=[]
for i in list(pairs.a)+list(pairs.b):
    fn=os.path.join(F,f'site_{i}.json')
    if not os.path.exists(fn): continue
    v={}
    for r in json.load(open(fn)):
        a=np.array(r['data'],float); sc=float(r['scale']); b=r['b']
        a=a[a>7500] if b.startswith('LST') else a[(a<=32700)&(a>-32767)] if b=='LE_500m' else a[(a<32700)&(a>=0)]
        if len(a): v.setdefault(b,[]).append(a.mean()*sc)
    m=lambda b: np.mean(v[b]) if b in v else np.nan
    rows.append(dict(i=i,Tday=m('LST_Day_1km'),Tnight=m('LST_Night_1km'),LE=m('LE_500m')/86400,npp=m('Npp_500m')))
S=pd.DataFrame(rows).set_index('i').join(plots[['state','LAT','LON','ELEV','INVYR','richness','trees','ba']]); S['T']=(S.Tday+S.Tnight)/2; S['ceiling']=S.LE/(kB*S['T']*np.log(2))
ok=S[(S.LE>0)&(S.npp>0)&S['T'].notna()]; P=pairs[pairs.a.isin(ok.index)&pairs.b.isin(ok.index)]; a=ok.loc[P.a].reset_index(drop=True); b=ok.loc[P.b].reset_index(drop=True)
print('plots with satellite data',len(ok),'| usable pairs',len(P)); print(ok[['richness','trees','ba','npp','LE','Tday','ceiling']].describe().loc[['min','50%','max']].T.round(3).to_string())
D=pd.DataFrame(dict(R=np.log(a.richness/b.richness),B=np.log(a.ba/b.ba),C=np.log(a.ceiling/b.ceiling),N=np.log(a.npp/b.npp),Td=a.Tday-b.Tday,LE=np.log(a.LE/b.LE),T=np.log(a['T']/b['T'])))
print('pairs with equal richness',int((D.R==0).sum()),'| median |dlog richness|',round(D.R.abs().median(),3))
rng=np.random.default_rng(20261228)
def fit(X,y): return np.linalg.lstsq(X,y,rcond=None)[0][0]
def rep(name,y,ctrl=False,k=1.0):
    X=D[['R','B']].values if ctrl else D[['R']].values; y=np.asarray(y); n=len(y)
    bs=[fit(X[i],y[i]) for i in (rng.integers(0,n,n) for _ in range(2000))]; lo,hi=np.percentile(bs,[2.5,97.5]); print(f'{name}: {k*fit(X,y):.3f} [{k*lo:.3f}, {k*hi:.3f}]')
L=np.log(2)
print('--- plain'); rep('PRIMARY log ceiling per log tree richness',D.C); rep('  heat part (log evaporation flux)',D.LE); rep('  temperature part (minus log T)',-D['T']); rep('log plant growth per log richness',D.N); rep('daytime temp, K per doubling of richness',D.Td,False,L)
print('--- holding basal area fixed'); rep('log ceiling per log richness',D.C,True); rep('log plant growth per log richness',D.N,True); rep('daytime temp, K per doubling of richness',D.Td,True,L)
X=D[['B','R']].values; print('basal area own slopes (holding richness): ceiling',round(fit(X,D.C.values),3),'| plant growth',round(fit(X,D.N.values),3),'| daytime K per doubling',round(L*fit(X,D.Td.values),3))
cs=[]
for _ in range(1000):
    num=den=0
    for s,g in ok.loc[list(P.a)+list(P.b)].groupby('state'):
        p=rng.permutation(g.index.values); h=len(p)//2; A=ok.loc[p[:h]]; Bq=ok.loc[p[h:2*h]]; x=np.log(A.richness.values/Bq.richness.values); y=np.log(A.ceiling.values/Bq.ceiling.values); num+=(x*y).sum(); den+=(x*x).sum()
    cs.append(num/den)
print('--- control, random re-pairing within state: slope mean',round(np.mean(cs),3),'95% range',np.round(np.percentile(cs,[2.5,97.5]),3))
for s,g in D.assign(state=P.state.values).groupby('state'): print('  ',s,'n',len(g),'ceiling slope',round((g.R*g.C).sum()/max((g.R*g.R).sum(),1e-12),3))
out=ok.reset_index().merge(pd.concat([pairs[['pair','a']].rename(columns={'a':'i'}),pairs[['pair','b']].rename(columns={'b':'i'})]),on='i')
out=out[['pair','state','LAT','LON','ELEV','INVYR','richness','trees','ba','npp','LE','Tday','Tnight','ceiling']].rename(columns={'LAT':'lat_blurred','LON':'lon_blurred','ELEV':'elev_ft','INVYR':'inventory_year','richness':'tree_species','trees':'live_trees','ba':'basal_area_sqft_per_acre','npp':'plant_growth_kgC_m2_yr','LE':'evaporation_flux_W_m2','Tday':'summer_day_K','Tnight':'summer_night_K','ceiling':'ceiling_bits_s_m2'}).sort_values('pair')
out.to_csv('forest_plot_pairs.csv',index=False); print(os.path.abspath('forest_plot_pairs.csv'),len(out))
