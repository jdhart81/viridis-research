import json, urllib.request, time, pandas as pd, numpy as np, os
C='/root/claude-science-work/claude-042486f3/.cache/restore'; base='https://modis.ornl.gov/rst/api/v1/'
def gj(u):
    r=urllib.request.urlopen(urllib.request.Request(u,headers={'Accept':'application/json'}),timeout=90); return json.loads(r.read())
t=time.time()
try:
    b=gj(base+'MOD44B/bands'); print([x['band'] for x in b['bands']])
    d=gj(base+'MOD44B/dates?latitude=10.34&longitude=76.96'); ds=[x['modis_date'] for x in d['dates']]; print(ds[-8:])
    s=gj(base+'MOD44B/subset?latitude=10.34&longitude=76.96&band=Percent_Tree_Cover&startDate=A2019065&endDate=A2019065&kmAboveBelow=2&kmLeftRight=2')
    print(list(s.keys()), s.get('nrows'),s.get('ncols'),s.get('cellsize'),s.get('scale'), len(s['subset']), np.array(s['subset'][0]['data'])[:12], round(time.time()-t,1),'s')
except Exception as e: print(type(e).__name__, str(e)[:300])
