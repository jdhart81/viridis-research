import pandas as pd, glob, os, json, urllib.request
C='/root/claude-science-work/claude-042486f3/.cache/restore'
pd.set_option('display.width',250,'display.max_columns',40,'display.max_colwidth',50,'display.max_rows',200)
print(open(f'{C}/8360228/README.md',encoding='utf-8',errors='replace').read()[:6000])
for f in ['chronosequence.csv','np_percent_cover.csv','metadata.csv']:
    d=pd.read_csv(f'{C}/8360228/{f}',encoding='latin-1',low_memory=False); print('\n',f,d.shape); print(d.head(4).to_string())
    for c in d.columns:
        if d[c].nunique()<45: print('  ',c,d[c].nunique(),list(d[c].dropna().unique()[:45]))
b=pd.read_csv(f'{C}/6562629/BF_Transects_PI_Combined11-22_Tidy.csv',encoding='latin-1',low_memory=False)
print('\nBeeFlat'); print(b.head(3).to_string())
for c in ['Project.Phase','Habitat','Restoration','Data.Type','Slope.Aspect']: print(c, b[c].value_counts(dropna=False).to_dict())
print(b.groupby(['Restoration.Type','Year'])['Polygon.ID'].nunique().unstack().to_string())
print(b.groupby(['Restoration.Type','Polygon.ID']).agg(years=('Year','nunique'),yor=('Year.of.Restoration',lambda s:sorted(s.unique())[:6]),tr=('Transect','nunique'),pins=('Pin.Num','max'),hab=('Habitat','first')).to_string())
# retry two more records
for rid in [5533358,4015462]:
    try:
        r=json.load(urllib.request.urlopen(f'https://zenodo.org/api/records/{rid}',timeout=60)); d=f'{C}/{rid}'; os.makedirs(d,exist_ok=True)
        print('\n=====',rid,r['metadata']['title'][:110],(r['metadata'].get('license') or {}).get('id'))
        for f in r['files']:
            p=f"{d}/{f['key']}"
            if not os.path.exists(p): urllib.request.urlretrieve(f['links']['self'],p)
            print('--',f['key'],f['size'])
            if f['key'].lower().endswith('.txt'): print(open(p,encoding='latin-1').read()[:3000])
            if f['key'].lower().endswith('.csv'):
                x=pd.read_csv(p,encoding='latin-1',low_memory=False); print(x.shape, list(x.columns)[:30]); print(x.head(3).to_string()[:900])
    except Exception as e: print(rid,'ERR',type(e).__name__,e)
