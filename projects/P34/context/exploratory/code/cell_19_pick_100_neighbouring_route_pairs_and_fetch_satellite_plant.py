# Cell 19: Pick 100 neighbouring route pairs and fetch satellite plant growth, evaporation flux and summer surface temperature for each route (cached per route)
# Exploratory analysis, 2026-12-28. Run in order; cells share files under $CS_WORKDIR/.cache.

import os, json, time, urllib.request, urllib.error, numpy as np, pandas as pd
from concurrent.futures import ThreadPoolExecutor
W=os.environ['CS_WORKDIR']; G=os.path.join(W,'.cache','gaia'); os.makedirs(G,exist_ok=True)
rt=pd.read_pickle(os.path.join(W,'.cache','bbs','rt.pkl')).dropna(subset=['Latitude','Longitude','native_richness']).reset_index(drop=True)
pf=os.path.join(G,'pairs.csv')
if os.path.exists(pf): pairs=pd.read_csv(pf)
else:
    rng=np.random.default_rng(20261228); lat=np.radians(rt.Latitude.values); lon=np.radians(rt.Longitude.values); used=np.zeros(len(rt),bool); out=[]
    for i in rng.permutation(len(rt)):
        if used[i] or len(out)>=100: continue
        d=6371*2*np.arcsin(np.sqrt(np.sin((lat-lat[i])/2)**2+np.cos(lat)*np.cos(lat[i])*np.sin((lon-lon[i])/2)**2))
        c=np.where((d>=20)&(d<=60)&(~used)&(rt.BCR.values==rt.BCR.values[i]))[0]; c=c[c!=i]
        if len(c)==0: continue
        j=rng.choice(c); used[i]=used[j]=True; out.append((len(out),rt.rid[i],rt.rid[j],round(d[j],1)))
    pairs=pd.DataFrame(out,columns=['pair','rid_a','rid_b','km']); pairs.to_csv(pf,index=False)
print('pairs',len(pairs),'median km',pairs.km.median())
sites=rt.set_index('rid').loc[list(pairs.rid_a)+list(pairs.rid_b),['Latitude','Longitude']]
base='https://modis.ornl.gov/rst/api/v1/'; yrs=list(range(2003,2022,2))
jobs=[('MOD11A2','LST_Day_1km',f'A{y}185',f'A{y}241') for y in yrs]+[('MOD11A2','LST_Night_1km',f'A{y}185',f'A{y}241') for y in yrs]+[('MOD16A2GF','LE_500m',f'A{y}185',f'A{y}241') for y in yrs]+[('MOD17A3HGF','Npp_500m',a,b) for a,b in [('A2001001','A2010001'),('A2011001','A2020001'),('A2021001','A2023001')]]
def get(u):
    for k in range(5):
        try: return json.loads(urllib.request.urlopen(urllib.request.Request(u,headers={'Accept':'application/json'}),timeout=90).read())
        except urllib.error.HTTPError as e:
            if e.code in (401,403): raise
            time.sleep(3*(k+1))
        except Exception: time.sleep(3*(k+1))
    return None
def site(rid):
    fn=os.path.join(G,f'site_{rid}.json')
    if os.path.exists(fn): return 1
    la,lo=sites.loc[rid]; res=[]; miss=0
    for p,b,s,e in jobs:
        d=get(f'{base}{p}/subset?latitude={la}&longitude={lo}&band={b}&startDate={s}&endDate={e}&kmAboveBelow=1&kmLeftRight=1')
        if d is None: miss+=1; continue
        for r in d['subset']: res.append(dict(p=p,b=b,date=r['calendar_date'],data=r['data'],scale=d.get('scale'),units=d.get('units')))
    if miss<=3: json.dump(res,open(fn+'.tmp','w')); os.replace(fn+'.tmp',fn); return 1
    return 0
t0=time.time(); done=0
with ThreadPoolExecutor(8) as ex:
    for k,ok in enumerate(ex.map(site,list(sites.index))):
        done+=ok
        if k%20==0: print(k,'routes',done,'ok',round((time.time()-t0)/60,1),'min',flush=True)
print('finished',done,'of',len(sites),round((time.time()-t0)/60,1),'min')
