# Cell 1: Fetch the BBS 1966-2023 50-stop data from USGS ScienceBase
# Exploratory analysis, 2026-12-28. Run in order; cells share files under $CS_WORKDIR/.cache.

import os, urllib.request, json, zipfile, io
cache=os.path.join(os.environ['CS_WORKDIR'],'.cache','bbs'); os.makedirs(cache,exist_ok=True)
item='66d9ed16d34eef5af66d534b'
try:
    meta=json.load(urllib.request.urlopen(f'https://www.sciencebase.gov/catalog/item/{item}?format=json',timeout=60))
    for f in meta.get('files',[]): print(f['name'],f.get('size'),f.get('url'))
    json.dump(meta,open(os.path.join(cache,'item.json'),'w'))
except Exception as e:
    print('ERR',type(e).__name__,str(e)[:300])
