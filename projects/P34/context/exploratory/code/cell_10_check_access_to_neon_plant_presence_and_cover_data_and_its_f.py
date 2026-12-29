# Cell 10: Check access to NEON plant presence and cover data and its file layout (no outcomes)
# Exploratory analysis, 2026-12-28. Run in order; cells share files under $CS_WORKDIR/.cache.

import os, json, urllib.request, io, pandas as pd
cache=os.path.join(os.environ['CS_WORKDIR'],'.cache','neon'); os.makedirs(cache,exist_ok=True)
def get(u,t=60): return urllib.request.urlopen(urllib.request.Request(u,headers={'Accept':'application/json'}),timeout=t).read()
try:
    p=json.loads(get('https://data.neonscience.org/api/v0/products/DP1.10058.001'))['data']
    json.dump(p,open(os.path.join(cache,'product.json'),'w'))
    sc=p['siteCodes']; nm=sum(len(s['availableMonths']) for s in sc)
    print(p['productName'],'| sites',len(sc),'| site-months',nm)
    s=sc[0]; print(s['siteCode'],s['availableMonths'][:12])
    d=json.loads(get(s['availableDataUrls'][2]))['data']
    for f in d['files'][:40]: print(f['name'],f['size'])
    f=[x for x in d['files'] if 'div_1m2Data' in x['name'] and 'basic' in x['name']][0]
    df=pd.read_csv(io.BytesIO(get(f['url']))); print(df.shape); print(df.columns.tolist()); print(df[['plotID','subplotID','endDate','boutNumber','divDataType','taxonID','percentCover']].head(8).to_string())
    print(sorted(df.subplotID.astype(str).unique())[:20], df.plotID.nunique())
except Exception as e: print('ERR',type(e).__name__,str(e)[:400])
