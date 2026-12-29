# Cell 22: Download forest inventory files for five states, build plot richness, pick 100 neighbouring plot pairs, fetch satellite values (cached)
# Exploratory analysis, 2026-12-28. Run in order; cells share files under $CS_WORKDIR/.cache.

import os, json, time, urllib.request, urllib.error, numpy as np, pandas as pd
from concurrent.futures import ThreadPoolExecutor
W=os.environ['CS_WORKDIR']; F=os.path.join(W,'.cache','fia'); os.makedirs(F,exist_ok=True)
base='https://apps.fs.usda.gov/fia/datamart/CSV/'; states=['VT','MO','OR','WI','GA']
def dl(f):
    p=os.path.join(F,f)
    if not os.path.exists(p): urllib.request.urlretrieve(base+f,p+'.tmp'); os.replace(p+'.tmp',p)
    return f,round(os.path.getsize(p)/1e6)
t0=time.time()
with ThreadPoolExecutor(5) as ex: print(list(ex.map(dl,[f'{s}_{k}.csv' for s in states for k in ('PLOT','COND','TREE')])),round((time.time()-t0)/60,1),'min',flush=True)
pf=os.path.join(F,'plots.pkl')
if os.path.exists(pf): plots=pd.read_pickle(pf)
else:
    out=[]
    for s in states:
        pl=pd.read_csv(os.path.join(F,f'{s}_PLOT.csv'),usecols=['CN','INVYR','STATECD','UNITCD','COUNTYCD','PLOT','PLOT_STATUS_CD','DESIGNCD','LAT','LON','ELEV'],low_memory=False)
        pl=pl[(pl.INVYR>=2012)&(pl.INVYR<9999)&(pl.PLOT_STATUS_CD==1)&(pl.DESIGNCD==1)].sort_values('INVYR').drop_duplicates(['STATECD','UNITCD','COUNTYCD','PLOT'],keep='last')
        co=pd.read_csv(os.path.join(F,f'{s}_COND.csv'),usecols=['PLT_CN','COND_STATUS_CD','CONDPROP_UNADJ','STDORGCD'],low_memory=False)
        n=co.groupby('PLT_CN').size(); co=co[co.PLT_CN.map(n)==1]; co=co[(co.COND_STATUS_CD==1)&(co.CONDPROP_UNADJ>=0.999)&(co.STDORGCD==0)]
        pl=pl[pl.CN.isin(co.PLT_CN)]
        tr=[]
        for ch in pd.read_csv(os.path.join(F,f'{s}_TREE.csv'),usecols=['PLT_CN','STATUSCD','SPCD','DIA','TPA_UNADJ'],chunksize=500000,low_memory=False):
            tr.append(ch[ch.PLT_CN.isin(pl.CN)&(ch.STATUSCD==1)&(ch.DIA>=5)])
        tr=pd.concat(tr); g=tr.assign(ba=0.005454*tr.DIA**2*tr.TPA_UNADJ).groupby('PLT_CN').agg(richness=('SPCD','nunique'),trees=('SPCD','size'),ba=('ba','sum'))
        pl=pl.merge(g,left_on='CN',right_index=True); pl=pl[(pl.trees>=5)&pl.LAT.notna()&pl.ELEV.notna()&(pl.ba>0)]; pl['state']=s; out.append(pl); print(s,'eligible plots',len(pl),flush=True)
    plots=pd.concat(out).reset_index(drop=True); plots.to_pickle(pf)
prf=os.path.join(F,'pairs.csv')
if os.path.exists(prf): pairs=pd.read_csv(prf)
else:
    rng=np.random.default_rng(20261228); out=[]
    for s in states:
        P=plots[plots.state==s]; idx=P.index.values; lat=np.radians(P.LAT.values); lon=np.radians(P.LON.values); el=P.ELEV.values; used=np.zeros(len(P),bool); k=0
        for i in rng.permutation(len(P)):
            if used[i] or k>=20: continue
            d=6371*2*np.arcsin(np.sqrt(np.sin((lat-lat[i])/2)**2+np.cos(lat)*np.cos(lat[i])*np.sin((lon-lon[i])/2)**2))
            c=np.where((d>=5)&(d<=30)&(~used)&(np.abs(el-el[i])<=500))[0]; c=c[c!=i]
            if len(c)==0: continue
            j=rng.choice(c); used[i]=used[j]=True; out.append((f'{s}{k}',s,idx[i],idx[j],round(d[j],1))); k+=1
    pairs=pd.DataFrame(out,columns=['pair','state','a','b','km']); pairs.to_csv(prf,index=False)
print('pairs',len(pairs),pairs.state.value_counts().to_dict(),'median km',pairs.km.median(),flush=True)
sites=plots.loc[list(pairs.a)+list(pairs.b),['LAT','LON']]
api='https://modis.ornl.gov/rst/api/v1/'; yrs=[2005,2009,2013,2017,2021]
jobs=[(p,b,f'A{y}185',f'A{y}241') for p,b in [('MOD11A2','LST_Day_1km'),('MOD11A2','LST_Night_1km'),('MOD16A2GF','LE_500m')] for y in yrs]+[('MOD17A3HGF','Npp_500m',a,b) for a,b in [('A2001001','A2010001'),('A2011001','A2020001'),('A2021001','A2023001')]]
def get(u):
    for k in range(5):
        try: return json.loads(urllib.request.urlopen(urllib.request.Request(u,headers={'Accept':'application/json'}),timeout=90).read())
        except urllib.error.HTTPError as e:
            if e.code in (401,403): raise
            time.sleep(3*(k+1))
        except Exception: time.sleep(3*(k+1))
    return None
def site(i):
    fn=os.path.join(F,f'site_{i}.json')
    if os.path.exists(fn): return 1
    la,lo=sites.loc[i]; res=[]; miss=0
    for p,b,s,e in jobs:
        d=get(f'{api}{p}/subset?latitude={la}&longitude={lo}&band={b}&startDate={s}&endDate={e}&kmAboveBelow=1&kmLeftRight=1')
        if d is None: miss+=1; continue
        for r in d['subset']: res.append(dict(b=b,date=r['calendar_date'],data=r['data'],scale=d.get('scale')))
    if miss<=2: json.dump(res,open(fn+'.tmp','w')); os.replace(fn+'.tmp',fn); return 1
    return 0
t0=time.time(); done=0
with ThreadPoolExecutor(8) as ex:
    for k,ok in enumerate(ex.map(site,list(sites.index))):
        done+=ok
        if k%25==0: print(k,done,round((time.time()-t0)/60,1),'min',flush=True)
print('finished',done,'of',len(sites),round((time.time()-t0)/60,1),'min')
