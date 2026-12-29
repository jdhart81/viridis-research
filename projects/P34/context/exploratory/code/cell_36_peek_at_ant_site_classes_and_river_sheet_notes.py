am=pd.read_excel(f'{C}/5012595/Ant data for EE paper and Dryad.xlsx',sheet_name=1); am.columns=[str(c).replace('\n',' ') for c in am.columns]
print(am.iloc[:50,11:14].dropna(how='all').to_string()[:1800])
print(a.groupby([a.columns[6],a.columns[5]])[a.columns[0]].nunique().to_string()); print(a[a.columns[4]].describe()[['min','50%','max']].to_dict(), a.columns.tolist())
inf=x['Info']; print([str(v)[:300] for v in inf.values.ravel()][:24])
o2=o.groupby(['site','treat']).apply(lambda g:g[['year','month','day','period']].drop_duplicates().shape[0]).unstack(); print(o2.to_string())
