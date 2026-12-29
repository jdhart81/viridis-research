# Cell 17: Run the pre-declared all-kingdoms BioTIME test: modes of real change against richness for flora, fauna, fungi, micro and macro
# Exploratory analysis, 2026-12-28. Run in order; cells share files under $CS_WORKDIR/.cache.

import os, zipfile, warnings, numpy as np, pandas as pd
warnings.filterwarnings('ignore')
cache=os.path.join(os.environ['CS_WORKDIR'],'.cache','biotime')
if 'q' not in globals():
    pk=os.path.join(cache,'query.pkl')
    try: q=pd.read_pickle(pk)
    except Exception:
        z=zipfile.ZipFile(os.path.join(cache,'BioTIMEQuery_24_06_2021.zip')); q=pd.read_csv(z.open(z.infolist()[0].filename),low_memory=False)
    m=pd.read_csv(os.path.join(cache,'BioTIMEMetadata_24_06_2021.csv'),encoding='latin-1')
ab='sum.allrawdata.ABUNDANCE'; spc='GENUS_SPECIES'; meta=m.set_index('STUDY_ID')
seen=set(pd.read_csv('/home/claude/results/biotime_richness_modes.csv').study); print('already seen',len(seen))
grp={'Terrestrial plants':'flora','Marine plants':'flora','Freshwater plants':'flora','Fungi':'fungi','All':'mixed'}
kw=['plankton','diatom','microalga','bacteri','microb','protist','foramin','ciliat','rotifer','nematod','meiofauna']
def one(df,shift=False):
    df=df[df[ab]>0]
    if df.empty: return 'empty'
    ns=df.groupby('YEAR').SAMPLE_DESC.nunique(); ky=np.array(sorted(ns.index[ns>=4]))
    if len(ky)<10: return 'kept_years'
    sub=df[df.YEAR.isin(ky)]
    sy=sub[['YEAR','SAMPLE_DESC']].drop_duplicates().sort_values(['YEAR','SAMPLE_DESC'])
    sy['h']=sy.groupby('YEAR').cumcount()%2; nh=sy.groupby(['h','YEAR']).size()
    sub=sub.merge(sy,on=['YEAR','SAMPLE_DESC'])
    t=sub.groupby([spc,'h','YEAR'])[ab].sum().unstack('YEAR').reindex(columns=ky).fillna(0)
    def half(h):
        try: x=t.xs(h,level='h')
        except KeyError: return None
        return x/nh.xs(h).reindex(ky).values
    A=half(0);B=half(1)
    if A is None or B is None: return 'species'
    sp=A.index.intersection(B.index); A=A.loc[sp];B=B.loc[sp]; use=((A>0).sum(1)>=5)&((B>0).sum(1)>=5)
    A=A[use].values;B=B[use].values;S=A.shape[0]
    if S<3: return 'species'
    xmin=min(A[A>0].min(),B[B>0].min()); gap=np.diff(ky)<=2
    dA=np.diff(np.log(A/xmin+1),axis=1)[:,gap]; dB=np.diff(np.log(B/xmin+1),axis=1)[:,gap]; n=dA.shape[1]
    if n<8: return 'transitions'
    if shift: dB=np.roll(dB,n//2,axis=1)
    v=[]
    for k in (0,1):
        a=dA[:,k::2];b=dB[:,k::2]; v.append(((a-a.mean(1,keepdims=True))*(b-b.mean(1,keepdims=True))).mean(1))
    Te,To,Q=v[0].sum(),v[1].sum(),(v[0]*v[1]).sum()
    return dict(years=len(ky),samples=float(ns[ky].median()),S=S,Te=Te,To=To,Q=Q,M=(Te*To/Q if min(Te,To,Q)>0 else np.nan))
rows=[];rows0=[];why={}
for sid,df in q.groupby('STUDY_ID'):
    at=meta.loc[sid,'ABUNDANCE_TYPE'] if sid in meta.index else None
    if not isinstance(at,str) or 'presence' in at.lower(): why['type']=why.get('type',0)+1; continue
    r=one(df)
    if isinstance(r,dict):
        mm=meta.loc[sid]; txt=(str(mm.ORGANISMS)+' '+str(mm.TITLE)).lower()
        ex=dict(study=sid,taxa=mm.TAXA,group=grp.get(mm.TAXA,'fauna'),micro=any(k in txt for k in kw),area=mm.AREA_SQ_KM,realm=mm.REALM,seen=sid in seen)
        r.update(ex); rows.append(r); r0=one(df,True); r0.update(ex); rows0.append(r0)
    else: why[r]=why.get(r,0)+1
R=pd.DataFrame(rows);R0=pd.DataFrame(rows0)
R.to_pickle(os.path.join(cache,'allk_modes.pkl'));R0.to_pickle(os.path.join(cache,'allk_modes_control.pkl'))
print('dropped by first failed rule:',why); print('eligible',len(R),'| M defined',R.M.notna().sum(),'| of those not seen before',(R.M.notna()&~R.seen).sum())
D=R[R.M.notna()].copy(); D['ext']=pd.qcut(D.area.rank(method='first'),3,labels=['small','middle','large'])
print(D.groupby('group').size().to_dict(),'| micro',int(D.micro.sum()),'macro',int((~D.micro).sum())); print('area thirds (sq km) cut points',np.round(D.area.quantile([1/3,2/3]).values,1))
rng=np.random.default_rng(20261228)
def slope(d,ctrl=True,area=False):
    X=[np.ones(len(d)),np.log(d.S.values)]
    if ctrl:
        X+=[np.log(d.samples.values),np.log(d.years.values)]+[(d.group==g).values.astype(float) for g in sorted(d.group.unique())[1:]]
    if area: X.append(np.log(d.area.clip(lower=1e-6).fillna(d.area.median()).values))
    return np.linalg.lstsq(np.column_stack(X),np.log(d.M.values),rcond=None)[0][1]
def ci(d,ctrl=True,area=False,B=2000):
    d=d[d.M.notna()].reset_index(drop=True);n=len(d)
    if n<6: return f'n={n}, too few'
    bs=[slope(d.iloc[rng.integers(0,n,n)],ctrl,area) for _ in range(B)]; lo,hi=np.nanpercentile(bs,[2.5,97.5])
    return f'b={slope(d,ctrl,area):.2f} [{lo:.2f}, {hi:.2f}] n={n} medianS={d.S.median():.0f} medianM={d.M.median():.1f} medianM/S={(d.M/d.S).median():.2f}'
print('PRIMARY (not seen before, controls):',ci(D[~D.seen]))
print('all eligible, controls:',ci(D)); print('all eligible, controls + log area:',ci(D,True,True)); print('all eligible, no controls:',ci(D,False))
for g in ['flora','fauna','fungi','mixed']: print(' ',g,ci(D[D.group==g]))
print('  micro',ci(D[D.micro])); print('  macro',ci(D[~D.micro]))
for e in ['small','middle','large']: print('  extent',e,ci(D[D.ext==e]))
print(D.groupby('taxa').agg(n=('M','size'),medS=('S','median'),medM=('M','median')).round(1).to_string())
print('NEGATIVE CONTROL: M defined in',R0.M.notna().sum(),'of',len(R0),'| real',R.M.notna().sum(),'of',len(R),'| b:',ci(R0))
out=D[['study','taxa','group','micro','realm','area','years','samples','S','M','seen']].rename(columns={'S':'usable_species','M':'modes_of_real_change','area':'area_sq_km','samples':'median_samples_per_year','seen':'in_earlier_run'})
out.to_csv('biotime_all_kingdoms_modes.csv',index=False); print(os.path.abspath('biotime_all_kingdoms_modes.csv'))
