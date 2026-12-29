import json, urllib.request, urllib.parse, time
qs=['restored unrestored sites species abundance community','restoration "unrestored" community composition abundance','restored degraded reference sites invertebrate community abundance','restoration control plots species counts biodiversity recovery','rewetted drained peatland species abundance restored','restored stream unrestored reaches macroinvertebrate abundance','reforestation pasture control bird community abundance','restored wetland unrestored bird OR amphibian OR invertebrate abundance','soil microbial OR fungal community restored unrestored OTU table','oyster OR seagrass OR mangrove restored unrestored community abundance']
seen={}
for q in qs:
    for attempt in range(2):
        try:
            u='https://zenodo.org/api/records?'+urllib.parse.urlencode({'q':q,'type':'dataset','size':15})
            r=json.load(urllib.request.urlopen(u,timeout=60)); break
        except Exception as e: r=None; time.sleep(3)
    if not r: print('fail',q); continue
    for h in r['hits']['hits']:
        if h['id'] in seen: continue
        fs=h.get('files',[]); lic=(h['metadata'].get('license') or {}).get('id')
        seen[h['id']]=(h['metadata']['title'][:95],lic,round(sum(f.get('size',0) for f in fs)/1e6,1),[f['key'][-22:] for f in fs if f['key'].lower().endswith(('.csv','.xlsx','.xls','.txt','.zip'))][:4])
import pickle; pickle.dump(seen,open('/root/claude-science-work/claude-042486f3/.cache/restore/search2.pkl','wb'))
for k,v in seen.items(): print(k,'|',v[0],'|',v[1],'|',v[2],'MB|',v[3])
