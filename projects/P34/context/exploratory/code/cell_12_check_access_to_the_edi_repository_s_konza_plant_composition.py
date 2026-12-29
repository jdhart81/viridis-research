# Cell 12: Check access to the EDI repository's Konza plant composition package and its file layout (no outcomes)
# Exploratory analysis, 2026-12-28. Run in order; cells share files under $CS_WORKDIR/.cache.

import os, urllib.request, io, pandas as pd, re
cache=os.path.join(os.environ['CS_WORKDIR'],'.cache','edi'); os.makedirs(cache,exist_ok=True)
def get(u,t=120): return urllib.request.urlopen(u,timeout=t).read()
try:
    base='https://pasta.lternet.edu/package'
    rev=get(f'{base}/eml/knb-lter-knz/69').decode().split()[-1]; print('newest revision',rev)
    ents=get(f'{base}/data/eml/knb-lter-knz/69/{rev}').decode().split(); print(ents)
    eml=get(f'{base}/metadata/eml/knb-lter-knz/69/{rev}').decode()
    open(os.path.join(cache,'knz69_eml.xml'),'w').write(eml)
    print(re.findall(r'<title>(.*?)</title>',eml)[:2]); print(re.findall(r'<objectName>(.*?)</objectName>',eml))
    for e in ents:
        b=get(f'{base}/data/eml/knb-lter-knz/69/{rev}/{e}'); fn=os.path.join(cache,f'knz69_{e}.csv'); open(fn,'wb').write(b)
        df=pd.read_csv(io.BytesIO(b),low_memory=False,encoding='latin-1'); print(e,df.shape); print(df.columns.tolist()); print(df.head(4).to_string())
        for c in df.columns:
            if df[c].nunique()<80: print(c, sorted(df[c].dropna().unique().tolist())[:80])
except Exception as ex: print('ERR',type(ex).__name__,str(ex)[:400])
