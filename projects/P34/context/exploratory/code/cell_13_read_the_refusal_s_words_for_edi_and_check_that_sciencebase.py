# Cell 13: Read the refusal's words for EDI, and check that ScienceBase (used for the bird data) still answers
# Exploratory analysis, 2026-12-28. Run in order; cells share files under $CS_WORKDIR/.cache.

import urllib.request, urllib.error
for u in ['https://pasta.lternet.edu/package/eml/knb-lter-knz/69','https://www.sciencebase.gov/catalog/item/66d9ed16d34eef5af66d534b?format=json','https://zenodo.org/api/records?q=BioTIME&size=1']:
    try:
        r=urllib.request.urlopen(u,timeout=60); print(u,'->',r.status,r.read()[:120])
    except urllib.error.HTTPError as e: print(u,'->',e.code,dict(e.headers).get('Server'),e.read()[:300])
    except Exception as e: print(u,'->',type(e).__name__,str(e)[:300])
