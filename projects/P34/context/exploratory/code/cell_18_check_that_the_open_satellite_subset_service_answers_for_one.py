# Cell 18: Check that the open satellite subset service answers for one point (layout and speed only, no outcomes)
# Exploratory analysis, 2026-12-28. Run in order; cells share files under $CS_WORKDIR/.cache.

import urllib.request, json, time, os, pandas as pd
def gj(u):
    t=time.time(); r=urllib.request.urlopen(urllib.request.Request(u,headers={'Accept':'application/json'}),timeout=60); d=json.loads(r.read()); return d,round(time.time()-t,1)
base='https://modis.ornl.gov/rst/api/v1/'
try:
    p,dt=gj(base+'products'); names=[x['product'] for x in p['products']]; print(len(names),'products',dt,'s')
    for want in ['MOD11A2','MOD17A3HGF','MOD16A3GF','MOD16A2','MOD17A2H','MCD43A3','MOD13Q1']: print(want, [n for n in names if n.startswith(want)])
    for prod in ['MOD17A3HGF','MOD16A3GF','MOD11A2']:
        pr=[n for n in names if n.startswith(prod)]
        if not pr: continue
        b,dt=gj(base+pr[0]+'/bands'); print(pr[0],[x['band'] for x in b['bands']],dt,'s')
        d,dt=gj(base+pr[0]+'/dates?latitude=44.3&longitude=-72.7'); print('  dates',len(d['dates']),d['dates'][0],d['dates'][-1],dt,'s')
    s,dt=gj(base+'MOD11A2/subset?latitude=44.3&longitude=-72.7&band=LST_Day_1km&startDate=A2010185&endDate=A2010241&kmAboveBelow=0&kmLeftRight=0'); print('subset keys',list(s.keys()),'n',len(s['subset']),'scale',s.get('scale'),'units',s.get('units'),dt,'s')
except Exception as e:
    import urllib.error
    print('ERR',type(e).__name__,str(e)[:200], e.read()[:200] if isinstance(e,urllib.error.HTTPError) else '')
c=os.path.join(os.environ['CS_WORKDIR'],'.cache','bbs'); print(sorted(os.listdir(c)))
rt=pd.read_pickle(os.path.join(c,'rt.pkl')); print(rt.shape, rt.columns.tolist()[:14])
