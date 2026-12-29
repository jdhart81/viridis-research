import os, glob, pandas as pd, json, urllib.request, urllib.parse
W='/root/claude-science-work/claude-042486f3'
m=pd.read_csv(f'{W}/.cache/biotime/BioTIMEMetadata_24_06_2021.csv',encoding='latin-1')
txt=m.fillna('').astype(str).apply(lambda r:' '.join(r.values).lower(),axis=1)
for k in ['restor','rehabil','reforest','regenerat','recover','succession','abandon','fallow','replant','reclaim','rewild','reintroduc']:
    print(k, int(txt.str.contains(k).sum()))
print(m.GENERAL_TREAT.value_counts(dropna=False).to_string())
pd.set_option('display.width',250,'display.max_colwidth',60,'display.max_rows',80)
sel=m[txt.str.contains('restor|rehabil|reforest|reclaim|rewild|succession|abandon')][['STUDY_ID','REALM','TAXA','TITLE','GENERAL_TREAT','TREATMENT','TREAT_DATE','NUMBER_OF_SAMPLES','NUMBER_LAT_LONG','START_YEAR','END_YEAR']]
print(sel.to_string())
for q in ['restoration chronosequence species abundance reference control plots','restored reference degraded sites species abundance annual monitoring','prairie restoration chronosequence plant community composition','forest restoration plots species abundance repeated survey control']:
    try:
        u='https://zenodo.org/api/records?'+urllib.parse.urlencode({'q':q,'type':'dataset','size':12})
        r=json.load(urllib.request.urlopen(u,timeout=40)); print('\nQ:',q, r['hits']['total'])
        for h in r['hits']['hits']:
            fs=h.get('files',[]); print(' ',h['id'], h['metadata']['title'][:100], '|', round(sum(f.get('size',0) for f in fs)/1e6,1),'MB', [f['key'][-28:] for f in fs][:3])
    except Exception as e: print('zenodo', type(e).__name__, e)
