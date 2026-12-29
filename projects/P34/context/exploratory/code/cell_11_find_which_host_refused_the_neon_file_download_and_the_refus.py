# Cell 11: Find which host refused the NEON file download and the refusal's words
# Exploratory analysis, 2026-12-28. Run in order; cells share files under $CS_WORKDIR/.cache.

import os, json, urllib.request, urllib.error
from urllib.parse import urlsplit
cache=os.path.join(os.environ['CS_WORKDIR'],'.cache','neon')
p=json.load(open(os.path.join(cache,'product.json')))
s=p['siteCodes'][0]
def get(u,t=60): return urllib.request.urlopen(urllib.request.Request(u,headers={'Accept':'application/json'}),timeout=t)
try:
    d=json.loads(get(s['availableDataUrls'][2]).read())['data']
    print('listing ok', len(d['files']))
    for f in d['files'][:30]: print(f['name'],f['size'])
    f=[x for x in d['files'] if 'div_1m2Data' in x['name']][0]
    print(urlsplit(f['url']).hostname)
    try: get(f['url'])
    except urllib.error.HTTPError as e: print('file',e.code,e.read()[:300])
except urllib.error.HTTPError as e:
    print('listing',urlsplit(s['availableDataUrls'][2]).hostname,e.code,e.read()[:300])
