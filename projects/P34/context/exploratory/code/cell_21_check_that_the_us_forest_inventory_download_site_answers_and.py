# Cell 21: Check that the US forest inventory download site answers, and the file sizes for a few states (no outcomes)
# Exploratory analysis, 2026-12-28. Run in order; cells share files under $CS_WORKDIR/.cache.

import urllib.request, urllib.error
base='https://apps.fs.usda.gov/fia/datamart/CSV/'
for f in ['VT_PLOT.csv','VT_COND.csv','VT_TREE.csv','WI_TREE.csv','GA_TREE.csv','OR_TREE.csv','MO_TREE.csv','REF_SPECIES.csv']:
    try:
        r=urllib.request.urlopen(urllib.request.Request(base+f,method='HEAD'),timeout=60); print(f,r.status,round(int(r.headers.get('Content-Length',0))/1e6,1),'MB')
    except urllib.error.HTTPError as e: print(f,e.code,e.read()[:200])
    except Exception as e: print(f,type(e).__name__,str(e)[:200])
try:
    r=urllib.request.urlopen(urllib.request.Request(base+'VT_PLOT.csv',headers={'Range':'bytes=0-1500'}),timeout=60); print(r.read().decode()[:1500])
except Exception as e: print('range',e)
