# Cell 14: List candidate second datasets (BioTIME on Zenodo, amphibian routes on ScienceBase): file names and sizes only
# Exploratory analysis, 2026-12-28. Run in order; cells share files under $CS_WORKDIR/.cache.

import urllib.request, json, shutil, urllib.parse
def gj(u): return json.loads(urllib.request.urlopen(u,timeout=60).read())
print('disk free GB', round(shutil.disk_usage('/').free/1e9,1))
try:
    r=gj('https://zenodo.org/api/records?q=title:BioTIME&size=8&sort=mostrecent')
    for h in r['hits']['hits']:
        print(h['id'],h['metadata']['title'][:90],h['metadata'].get('publication_date'))
        for f in h.get('files',[]): print('    ',f['key'],round(f['size']/1e6,1),'MB')
except Exception as e: print('zen',e)
for q in ['North American Amphibian Monitoring Program anuran detection data','amphibian calling survey routes stops']:
    try:
        r=gj('https://www.sciencebase.gov/catalog/items?format=json&max=6&fields=title,files,summary&q='+urllib.parse.quote(q))
        for it in r['items']:
            print(it['id'],it['title'][:100])
            for f in it.get('files',[]) or []: print('    ',f['name'],round(f.get('size',0)/1e6,1),'MB')
    except Exception as e: print('sb',e)
