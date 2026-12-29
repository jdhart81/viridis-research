import os, json, urllib.request, pandas as pd, re, time
C='/root/claude-science-work/claude-042486f3/.cache/restore'; out=[]
def P(*a):
    s=' '.join(str(x) for x in a); out.append(s)
pat=re.compile(r'restor|control|unrestor|degrad|reference|remnant|natural|treat|created|benchmark|pasture|planted|rewet|drain',re.I)
def scan(df,name):
    P('  ',name,df.shape,'cols:',', '.join(map(str,df.columns[:14]))[:230])
    for c in df.columns[:60]:
        if df[c].dtype==object and 1<df[c].nunique()<=12:
            vals=df[c].astype(str).value_counts()
            if pat.search(str(c)) or any(pat.search(v) for v in vals.index): P('     >',c,dict(vals.head(8)))
for rid in [21916511,15044115,5012595,8088413,4965029,4995012,4731130,5274948]:
    try:
        for a in range(3):
            try: r=json.load(urllib.request.urlopen(f'https://zenodo.org/api/records/{rid}',timeout=60)); break
            except Exception as e: time.sleep(4); r=None
        if r is None: P(rid,'unreachable'); continue
        P('==',rid,r['metadata']['title'][:100],'|',(r['metadata'].get('license') or {}).get('id')); d=f'{C}/{rid}'; os.makedirs(d,exist_ok=True)
        for f in r['files']:
            k=f['key']; p=f'{d}/{k}'
            if f['size']>40e6 or not k.lower().endswith(('.csv','.xlsx','.xls','.txt','.md')): P('   skip',k,f['size']); continue
            if not os.path.exists(p): urllib.request.urlretrieve(f['links']['self'],p)
            try:
                if k.lower().endswith('.csv'): scan(pd.read_csv(p,encoding='latin-1',low_memory=False,sep=None,engine='python'),k)
                elif k.lower().endswith(('.xlsx','.xls')):
                    for sn,df in list(pd.read_excel(p,sheet_name=None).items())[:5]: scan(df,k+'/'+sn)
                else: P('   txt',k,open(p,encoding='latin-1').read()[:300].replace('\n',' '))
            except Exception as e: P('   ERR',k,type(e).__name__,str(e)[:80])
    except Exception as e: P(rid,'ERR',type(e).__name__,str(e)[:100])
open(f'{C}/screen2.txt','w').write('\n'.join(out)); print('\n'.join(out)[:9000])
