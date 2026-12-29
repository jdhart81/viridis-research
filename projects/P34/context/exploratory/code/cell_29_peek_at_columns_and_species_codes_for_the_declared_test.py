import pandas as pd, numpy as np
C='/root/claude-science-work/claude-042486f3/.cache/restore'
v=pd.read_csv(f'{C}/8360228/chronosequence.csv',encoding='latin-1',low_memory=False)
print(list(v.columns)[20:]); print(v.iloc[0,26:].to_dict())
print('pools',v.groupby(['location','pool_id']).ngroups, 'quadrats/pool', v.groupby(['location','pool_id'])['global_id'].nunique().describe()[['min','25%','50%','max']].to_dict())
print(v.groupby(['location','pool_id'])['time_since'].nunique().max(), v['type'].value_counts().to_dict())
b=pd.read_csv(f'{C}/6562629/BF_Transects_PI_Combined11-22_Tidy.csv',encoding='latin-1',low_memory=False)
t=b[b['Data.Type']=='T.PI']; print(t['Native.Non.Native'].value_counts(dropna=False).to_dict()); print(t[t['Native.Non.Native'].isna()|~t['Native.Non.Native'].isin(['Native','Non-Native','Non-native'])]['Species.Code'].value_counts().head(15).to_dict())
print('hits per polygon-year', t[t.Year.isin([2015,2017,2019])].groupby(['Polygon.ID','Year']).size().describe()[['min','25%','50%','max']].to_dict())
print(t.groupby('Polygon.ID')['Habitat'].nunique().max(), pd.crosstab(t.drop_duplicates('Polygon.ID')['Restoration.Type'], t.drop_duplicates('Polygon.ID')['Habitat']).to_string())
r=pd.read_csv(f'{C}/4015462/Retrospective_community_data_raw.csv',encoding='latin-1',low_memory=False)
print(r.iloc[:3,:8].to_string()); print(r.iloc[:,6:].stack().describe().to_dict()); print(list(r.columns[-5:]), r['sas'].tail(8).tolist())
f=pd.read_csv(f'{C}/4015462/Retrospective_full_data_final.csv',encoding='latin-1'); print(f[['site_id','type','age','quadrats']].head(3).to_string(), f.site_id.nunique())
d=pd.read_csv(f'{C}/5533358/data.csv',encoding='latin-1'); print(d.groupby('Site_ID').apply(lambda x: x[['Date','StartTime']].drop_duplicates().shape[0]).describe()[['min','25%','50%','max']].to_dict()); print(d.Number.describe()[['min','max']].to_dict(), d.Distance.describe()[['50%','max']].to_dict(), d.HSF.value_counts().to_dict())
