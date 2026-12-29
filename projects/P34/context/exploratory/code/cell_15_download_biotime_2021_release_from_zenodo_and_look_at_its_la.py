# Cell 15: Download BioTIME (2021 release) from Zenodo and look at its layout only: columns, study counts, sampling structure
# Exploratory analysis, 2026-12-28. Run in order; cells share files under $CS_WORKDIR/.cache.

import os, urllib.request, zipfile, pandas as pd, numpy as np
cache=os.path.join(os.environ['CS_WORKDIR'],'.cache','biotime'); os.makedirs(cache,exist_ok=True)
base='https://zenodo.org/api/records/5026943/files/'
for fn in ['BioTIMEQuery_24_06_2021.zip','BioTIMEMetadata_24_06_2021.csv']:
    p=os.path.join(cache,fn)
    if not os.path.exists(p): urllib.request.urlretrieve(base+fn+'/content',p)
    print(fn,round(os.path.getsize(p)/1e6,1),'MB')
z=zipfile.ZipFile(os.path.join(cache,'BioTIMEQuery_24_06_2021.zip')); print([(i.filename,round(i.file_size/1e6)) for i in z.infolist()])
q=pd.read_csv(z.open(z.infolist()[0].filename),low_memory=False)
print(q.shape); print(q.dtypes); print(q.head(3).to_string())
q.to_pickle(os.path.join(cache,'query.pkl'))
m=pd.read_csv(os.path.join(cache,'BioTIMEMetadata_24_06_2021.csv'),encoding='latin-1'); print(m.shape); print(m.columns.tolist())
print(m.TAXA.value_counts().to_string()); print(m.REALM.value_counts().to_string()); print(m.ABUNDANCE_TYPE.value_counts(dropna=False).to_string())
g=q.groupby('STUDY_ID').agg(years=('YEAR','nunique'),plots=('PLOT','nunique'),samples=('SAMPLE_DESC','nunique'),ll=('LATITUDE',lambda s:0))
ll=q.drop_duplicates(['STUDY_ID','LATITUDE','LONGITUDE']).groupby('STUDY_ID').size(); g['locs']=ll
print('studies',len(g),'| >=10 years',(g.years>=10).sum(),'| >=10 years and >=4 locations',((g.years>=10)&(g.locs>=4)).sum(),'| >=10y and >=4 plots',((g.years>=10)&(g.plots>=4)).sum())
