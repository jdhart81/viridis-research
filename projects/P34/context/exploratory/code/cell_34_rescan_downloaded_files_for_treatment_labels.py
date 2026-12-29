import glob
out=[]
def scan2(df,name):
    P('  ',name,df.shape,'cols:',', '.join(map(str,df.columns[:16]))[:260].replace('\n',' '))
    for c in df.columns[:80]:
        if df[c].dtype==object and 1<df[c].nunique()<=12:
            vals=df[c].astype(str).value_counts()
            if pat.search(str(c)) or any(pat.search(v) for v in vals.index): P('     >',c,dict(vals.head(8)))
for rid in [21916511,15044115,8088413,4965029,4731130,5274948]:
    P('==',rid)
    for p in sorted(glob.glob(f'{C}/{rid}/*.csv'))[:4]:
        try: scan2(pd.read_csv(p,encoding='latin-1',sep=None,engine='python'),os.path.basename(p))
        except Exception as e: P('ERR',p[-30:],str(e)[:80])
x=pd.read_excel(f'{C}/4995012/Hering_etal_JAPPL_2015_Data.xlsx',sheet_name=None)
P('== rivers', x['Info'].to_string()[:900])
for k in ['Fish','Benthic invertebrates','Aquatic Macrophytes','Ground Beetles']: P(k, x[k].shape, list(x[k].columns[1:])[:50], x[k].iloc[:,1:].apply(pd.to_numeric,errors='coerce').stack().describe()[['min','50%','max']].to_dict())
a=pd.read_excel(f'{C}/5012595/Ant data for EE paper and Dryad.xlsx',sheet_name=0); a.columns=[str(c).replace('\n',' ') for c in a.columns]
P('== ants', a.groupby(a.columns[6])[a.columns[0]].nunique().to_dict(), a[a.columns[4]].unique()[:10])
print('\n'.join(out)[:9500])
