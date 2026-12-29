# Cell 16: Run the pre-declared BioTIME test: modes of real change against richness across studies, non-birds primary
# Exploratory analysis, 2026-12-28. Run in order; cells share files under $CS_WORKDIR/.cache.

import os, zipfile, numpy as np, pandas as pd
cache=os.path.join(os.environ['CS_WORKDIR'],'.cache','biotime')
if 'q' not in globals():
    pk=os.path.join(cache,'query.pkl')
    if os.path.exists(pk): q=pd.read_pickle(pk)
    else:
        z=zipfile.ZipFile(os.path.join(cache,'BioTIMEQuery_24_06_2021.zip')); q=pd.read_csv(z.open(z.infolist()[0].filename),low_memory=False)
    m=pd.read_csv(os.path.join(cache,'BioTIMEMetadata_24_06_2021.csv'),encoding='latin-1')
ab=[c for c in q.columns if 'ABUNDANCE' in c.upper()][0]; spc='GENUS_SPECIES' if 'GENUS_SPECIES' in q.columns else 'ID_SPECIES'
print('abundance column',ab,'| species column',spc,'| rows',len(q))
print(m.ABUNDANCE_TYPE.value_counts(dropna=False).to_dict())
ok_types=[t for t in m.ABUNDANCE_TYPE.dropna().unique() if 'presence' not in t.lower()]
meta=m.set_index('STUDY_ID')
def one(df,shift=False):
    df=df[df[ab]>0].copy()
    if df.empty: return None
    df['site']=df.LATITUDE.round(5).astype(str)+'|'+df.LONGITUDE.round(5).astype(str)+'|'+df.PLOT.fillna('').astype(str)
    ny=df.YEAR.nunique()
    if ny<10: return 'years'
    pres=df.drop_duplicates(['site','YEAR']).assign(v=1).pivot(index='site',columns='YEAR',values='v').fillna(0)
    ks=pres.index[pres.sum(1)>=0.8*ny]
    if len(ks)<4: return 'sites'
    ky=pres.columns[pres.loc[ks].sum(0)==len(ks)]
    if len(ky)<10: return 'kept_years'
    ks=sorted(ks,key=lambda s:(float(s.split('|')[0]),float(s.split('|')[1]),s.split('|')[2]))
    half={s:i%2 for i,s in enumerate(ks)}
    sub=df[df.site.isin(ks)&df.YEAR.isin(ky)]
    xmin=sub[ab].min(); sub=sub.assign(h=sub.site.map(half))
    t=sub.groupby([spc,'h','YEAR'])[ab].sum().unstack('YEAR').reindex(columns=sorted(ky)).fillna(0)
    A=t.xs(0,level='h'); B=t.xs(1,level='h'); sp=A.index.intersection(B.index)
    A=A.loc[sp]; B=B.loc[sp]; use=((A>0).sum(1)>=5)&((B>0).sum(1)>=5)
    A=A[use].values; B=B[use].values; S=A.shape[0]
    if S<3: return 'species'
    yrs=np.array(sorted(ky)); gap=np.diff(yrs)<=2
    dA=np.diff(np.log(A/xmin+1),axis=1)[:,gap]; dB=np.diff(np.log(B/xmin+1),axis=1)[:,gap]; n=dA.shape[1]
    if n<8: return 'transitions'
    if shift: dB=np.roll(dB,n//2,axis=1)
    v=[]
    for k in (0,1):
        a=dA[:,k::2]; b=dB[:,k::2]; v.append(((a-a.mean(1,keepdims=True))*(b-b.mean(1,keepdims=True))).mean(1))
    Te,To,Q=v[0].sum(),v[1].sum(),(v[0]*v[1]).sum()
    return dict(sites=len(ks),years=len(ky),transitions=n,S=S,Te=Te,To=To,Q=Q,M=(Te*To/Q if min(Te,To,Q)>0 else np.nan))
rows=[];rows0=[];why={}
for sid,df in q.groupby('STUDY_ID'):
    if sid not in meta.index or meta.loc[sid,'ABUNDANCE_TYPE'] not in ok_types: why['type']=why.get('type',0)+1; continue
    r=one(df)
    if isinstance(r,dict):
        r.update(study=sid,taxa=meta.loc[sid,'TAXA'],realm=meta.loc[sid,'REALM']); rows.append(r)
        r0=one(df,True); r0.update(study=sid,taxa=r['taxa']); rows0.append(r0)
    else: why[r]=why.get(r,0)+1
R=pd.DataFrame(rows); R0=pd.DataFrame(rows0)
R.to_pickle(os.path.join(cache,'study_modes.pkl')); R0.to_pickle(os.path.join(cache,'study_modes_control.pkl'))
print('studies dropped, by first failed rule:',why)
print('eligible studies',len(R),'| with M defined',R.M.notna().sum(),'| by taxa (eligible / M defined):')
print(pd.concat([R.taxa.value_counts(),R[R.M.notna()].taxa.value_counts()],axis=1).to_string())
rng=np.random.default_rng(20261228)
def slope(D,controls=True):
    D=D[D.M.notna()]
    X=[np.ones(len(D)),np.log(D.S.values)]
    if controls:
        X+= [np.log(D.sites.values),np.log(D.years.values)]
        X+= [(D.taxa==t).values.astype(float) for t in sorted(D.taxa.unique())[1:]]
    return np.linalg.lstsq(np.column_stack(X),np.log(D.M.values),rcond=None)[0][1]
def ci(D,controls=True,B=2000):
    D=D[D.M.notna()].reset_index(drop=True); n=len(D)
    if n<6: return (np.nan,np.nan,np.nan,n)
    bs=[slope(D.iloc[rng.integers(0,n,n)],controls) for _ in range(B)]
    return (round(slope(D,controls),2),*np.round(np.nanpercentile(bs,[2.5,97.5]),2),n)
nb=R[R.taxa!='Birds']
print('PRIMARY non-bird, with controls (b, lo, hi, n):',ci(nb))
print('non-bird, no controls:',ci(nb,False))
from scipy.stats import spearmanr
d=nb[nb.M.notna()]; print('non-bird Spearman M vs S:',np.round(spearmanr(d.M,d.S),3),'| median M/S',round((d.M/d.S).median(),2),'| median S',d.S.median(),'| S range',d.S.min(),d.S.max(),'| median M',round(d.M.median(),1))
print('birds alone, with controls:',ci(R[R.taxa=='Birds']))
for t,g in nb.groupby('taxa'):
    if g.M.notna().sum()>=15: print(' ',t,ci(g))
nb0=R0[R0.taxa!='Birds']
print('NEGATIVE CONTROL (pairing broken): non-bird studies with M defined',nb0.M.notna().sum(),'of',len(nb0),'vs real',nb.M.notna().sum(),'of',len(nb),'| b:',ci(nb0))
print('share of summed real variance positive: real Te>0',round((nb.Te>0).mean(),2),'control',round((nb0.Te>0).mean(),2))
out=R[['study','taxa','realm','sites','years','transitions','S','M']].rename(columns={'S':'usable_species','M':'modes_of_real_change'})
out.to_csv('biotime_richness_modes.csv',index=False); print(os.path.abspath('biotime_richness_modes.csv'))
