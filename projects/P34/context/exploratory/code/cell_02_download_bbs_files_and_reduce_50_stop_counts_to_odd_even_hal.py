# Cell 2: Download BBS files and reduce 50-stop counts to odd/even half-route sums
# Exploratory analysis, 2026-12-28. Run in order; cells share files under $CS_WORKDIR/.cache.

import os, urllib.request, json, zipfile, io, numpy as np, pandas as pd, time
cache=os.path.join(os.environ['CS_WORKDIR'],'.cache','bbs'); os.makedirs(cache,exist_ok=True)
meta=json.load(open(os.path.join(cache,'item.json')))
urls={f['name']:f['url'] for f in meta['files']}
for n in ['50-StopData.zip','Routes.csv','Weather.csv','SpeciesList.csv']:
    p=os.path.join(cache,n)
    if not os.path.exists(p) or os.path.getsize(p)<1000:
        t=time.time(); urllib.request.urlretrieve(urls[n],p); print(n,os.path.getsize(p),round(time.time()-t,1),'s')
z=zipfile.ZipFile(os.path.join(cache,'50-StopData.zip')); names=z.namelist(); print(names[:15])
parts=[]
def handle(fobj):
    for ch in pd.read_csv(fobj,chunksize=400000,encoding='latin-1'):
        ch.columns=[c.strip() for c in ch.columns]
        stops=[c for c in ch.columns if c.lower().startswith('stop')]
        assert len(stops)==50, ch.columns
        odd=ch[[s for s in stops if int(s[4:])%2==1]].sum(axis=1)
        even=ch[[s for s in stops if int(s[4:])%2==0]].sum(axis=1)
        low={c.lower():c for c in ch.columns}
        parts.append(pd.DataFrame({'RouteDataID':ch[low['routedataid']],'CountryNum':ch[low['countrynum']],'StateNum':ch[low['statenum']],'Route':ch[low['route']],'RPID':ch[low['rpid']],'Year':ch[low['year']],'AOU':ch[low['aou']],'odd':odd.astype('int32'),'even':even.astype('int32')}))
for n in names:
    if n.endswith('/'): continue
    data=z.read(n)
    if n.lower().endswith('.zip'):
        zz=zipfile.ZipFile(io.BytesIO(data))
        for m in zz.namelist(): handle(zz.open(m))
    elif n.lower().endswith('.csv'): handle(io.BytesIO(data))
half=pd.concat(parts,ignore_index=True); del parts
half.to_parquet(os.path.join(cache,'half.parquet')) if False else half.to_pickle(os.path.join(cache,'half.pkl'))
print(half.shape, half.Year.min(), half.Year.max(), half.AOU.nunique())
w=pd.read_csv(os.path.join(cache,'Weather.csv'),encoding='latin-1'); print(w.columns.tolist()); print(w.RunType.value_counts().to_dict(), w.RPID.value_counts().head(3).to_dict())
r=pd.read_csv(os.path.join(cache,'Routes.csv'),encoding='latin-1'); print(r.columns.tolist(), len(r))
sp=pd.read_csv(os.path.join(cache,'SpeciesList.csv'),encoding='latin-1'); print(sp.columns.tolist())
print(sp[sp.apply(lambda x: any(k in str(x.values) for k in ['House Sparrow','European Starling','Rock Pigeon']),axis=1)].iloc[:, :4])
