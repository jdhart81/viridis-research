# Cell 20: Run the approved paired-route tests: cooling, steadiness, richness against the ceiling, exponential against power law, shuffled-pair control
# Exploratory analysis, 2026-12-28. Run in order; cells share files under $CS_WORKDIR/.cache.

import os, json, glob, numpy as np, pandas as pd
W=os.environ['CS_WORKDIR']; G=os.path.join(W,'.cache','gaia')
rt=pd.read_pickle(os.path.join(W,'.cache','bbs','rt.pkl')).set_index('rid'); pairs=pd.read_csv(os.path.join(G,'pairs.csv'))
kB=1.380649e-23; rows=[]; meta={}
for fn in glob.glob(os.path.join(G,'site_*.json')):
    rid=os.path.basename(fn)[5:-5]; rid=type(rt.index[0])(rid) if not isinstance(rt.index[0],str) else rid
    rec=json.load(open(fn)); v={}
    for r in rec:
        meta[r['b']]=(r['scale'],r['units']); a=np.array(r['data'],float); sc=float(r['scale'])
        if r['b'].startswith('LST'): a=a[a>7500]
        elif r['b']=='LE_500m': a=a[(a<=32700)&(a>-32767)]
        else: a=a[(a<32700)&(a>=0)]
        if len(a): v.setdefault(r['b'],{}).setdefault(r['date'][:4],[]).append(a.mean()*sc)
    def ann(b,minn=4): return pd.Series({y:np.mean(x) for y,x in v.get(b,{}).items() if len(x)>=minn})
    td,tn,le,npp=ann('LST_Day_1km'),ann('LST_Night_1km'),ann('LE_500m'),ann('Npp_500m',1)
    rows.append(dict(rid=rid,years_T=len(td),Tday=td.mean(),Tnight=tn.mean(),sdTday=td.std(),LE_Wm2=le.mean()/86400,npp=npp.mean()))
print('scale and units by band:',meta)
S=pd.DataFrame(rows).set_index('rid'); S['richness']=rt.native_richness.reindex(S.index); S['lat']=rt.Latitude.reindex(S.index); S['lon']=rt.Longitude.reindex(S.index)
S['T']=(S.Tday+S.Tnight)/2; S['swing']=S.Tday-S.Tnight; S['ceiling_bits_s_m2']=S.LE_Wm2/(kB*S['T']*np.log(2))
print('routes with data',len(S)); print(S[['Tday','Tnight','swing','sdTday','LE_Wm2','npp','richness','ceiling_bits_s_m2']].describe().loc[['count','min','50%','max']].T.to_string())
ok=S[(S.LE_Wm2>0)&(S.npp>0)&S['T'].notna()&(S.years_T>=5)&S.sdTday.notna()]
P=pairs[pairs.rid_a.isin(ok.index)&pairs.rid_b.isin(ok.index)]; a=ok.loc[P.rid_a].reset_index(drop=True); b=ok.loc[P.rid_b].reset_index(drop=True); print('usable pairs',len(P))
D=pd.DataFrame(dict(dlogN=np.log(a.npp/b.npp),dlogLE=np.log(a.LE_Wm2/b.LE_Wm2),dTday=a.Tday-b.Tday,dswing=a.swing-b.swing,dlogsd=np.log(a.sdTday/b.sdTday),dlogR=np.log(a.richness/b.richness),dlogC=np.log(a.ceiling_bits_s_m2/b.ceiling_bits_s_m2),dlogT=np.log(a['T']/b['T'])))
rng=np.random.default_rng(20261228)
def sl(x,y): return (x*y).sum()/(x*x).sum()
def rep(name,x,y,k=1.0):
    n=len(x); bs=[sl(x[i],y[i]) for i in (rng.integers(0,n,n) for _ in range(2000))]; lo,hi=np.percentile(bs,[2.5,97.5])
    print(f'{name}: {k*sl(x,y):.3f} [{k*lo:.3f}, {k*hi:.3f}] | pairs with opposite signs {np.mean(np.sign(x)*np.sign(y)<0):.2f}')
L=np.log(2)
print('--- G1 cooling (kelvin per doubling)'); rep('daytime temp vs plant growth',D.dlogN.values,D.dTday.values,L); rep('daytime temp vs evaporation flux',D.dlogLE.values,D.dTday.values,L)
print('--- G2 steadiness'); rep('day-night swing (K) per doubling of plant growth',D.dlogN.values,D.dswing.values,L); rep('log year-to-year spread per log plant growth',D.dlogN.values,D.dlogsd.values)
print('--- G3 PRIMARY'); rep('log ceiling per log richness',D.dlogR.values,D.dlogC.values); rep('  part from heat: log evaporation flux per log richness',D.dlogR.values,D.dlogLE.values); rep('  part from temperature: minus log T per log richness',D.dlogR.values,-D.dlogT.values); rep('log plant growth per log richness',D.dlogR.values,D.dlogN.values)
print('spread of within-pair richness ratio: median |dlogR|',round(D.dlogR.abs().median(),3))
x=ok.richness.values; y=np.log(ok.ceiling_bits_s_m2.values)
r2=lambda u: np.corrcoef(u,y)[0,1]**2
print('--- exponential vs power law across',len(ok),'routes: R2 log ceiling ~ richness',round(r2(x),3),'| R2 log ceiling ~ log richness',round(r2(np.log(x)),3),'| slope of log-log',round(np.polyfit(np.log(x),y,1)[0],2),'| corr sign',round(np.corrcoef(np.log(x),y)[0,1],2))
ids=list(P.rid_a)+list(P.rid_b); cs=[]
for _ in range(1000):
    p=rng.permutation(ids); h=len(p)//2; A=ok.loc[p[:h]]; B=ok.loc[p[h:]]
    cs.append(sl(np.log(A.richness.values/B.richness.values),np.log(A.ceiling_bits_s_m2.values/B.ceiling_bits_s_m2.values)))
print('--- control, random re-pairing: G3 slope mean',round(np.mean(cs),3),'95% range',np.round(np.percentile(cs,[2.5,97.5]),3))
print('median ceiling bits per second per square metre',f'{ok.ceiling_bits_s_m2.median():.3e}','| median T',round(ok["T"].median(),1),'| median LE',round(ok.LE_Wm2.median(),1))
ok.to_pickle(os.path.join(G,'routes.pkl'))
out=ok.reset_index().merge(pd.concat([pairs[['pair','rid_a']].rename(columns={'rid_a':'rid'}),pairs[['pair','rid_b']].rename(columns={'rid_b':'rid'})]),on='rid')
out=out[['pair','rid','lat','lon','richness','npp','LE_Wm2','Tday','Tnight','swing','sdTday','ceiling_bits_s_m2']].rename(columns={'rid':'route','richness':'native_bird_richness','npp':'plant_growth_kgC_m2_yr','LE_Wm2':'evaporation_flux_W_m2','Tday':'summer_day_K','Tnight':'summer_night_K','swing':'day_night_swing_K','sdTday':'year_to_year_sd_K'}).sort_values(['pair','route'])
out.to_csv('gaia_pairs.csv',index=False); print(os.path.abspath('gaia_pairs.csv'),len(out))
