rows=pd.read_pickle(f'{C}/rows_part1.pkl').values.tolist(); res=pd.read_pickle(f'{C}/res_part1.pkl').values.tolist()
# ---------- D4 prairies
r=pd.read_csv(f'{C}/4015462/Retrospective_community_data_raw.csv',encoding='latin-1',low_memory=False)
f=pd.read_csv(f'{C}/4015462/Retrospective_full_data_final.csv',encoding='latin-1').set_index('site_id')
bad=r[r.family.isna()]; print('prairie rows left out (no family):',len(bad), bad.sas.tolist()[:12]); r=r[r.family.notna()]
cols=r.columns[6:]; site=pd.Series([c.split('.')[0] for c in cols],index=cols); V=r[cols].apply(pd.to_numeric,errors='coerce').fillna(0).values
pv=[]
for s in site.unique():
    M=V[:,(site==s).values].T
    if M.shape[0]<10 or int(s) not in f.index: continue
    h,S,m=rare_units(M,10); ty=f.loc[int(s),'type']; ag=pd.to_numeric(f.loc[int(s),'age'],errors='coerce'); pv.append((s,ty,ag,h,S,m)); rows.append(('prairies',s,ty,ag,h,S,np.nan,m))
pv=pd.DataFrame(pv,columns=['site','type','age','H','S','M']); rs=pv[(pv.type!='Remnant')&pv.age.notna()]
print('prairies: restored sites',len(rs),'remnants',int((pv.type=='Remnant').sum())); print(pv.groupby('type')[['H','S','M']].mean().round(3).to_string())
res.append(('S1 prairies: slope of H per decade of age (bits)',len(rs),*[10*x for x in boot_slope(rs.age,rs.H)]))
res.append(('S1 prairies: slope of richness per decade (species)',len(rs),*[10*x for x in boot_slope(rs.age,rs.S)]))
res.append(('S1 prairies: slope of modes per decade',len(rs),*[10*x for x in boot_slope(rs.age,rs.M)]))
# ---------- D5 vernal pools
v=pd.read_csv(f'{C}/8360228/chronosequence.csv',encoding='latin-1',low_memory=False); v['pool']=v.location+'|'+v.pool_id.astype(str)
nq=v.groupby('pool').quadrat_id.nunique(); print('pools',len(nq),'quadrats per pool',nq.describe()[['min','25%','50%','max']].to_dict())
nQ=int(nq[nq>=6].min()); vs=v[v.species.notna()&(v.type!='other')&(v.percent_cover>0)]; vp=[]
for pl,g in v.groupby('pool'):
    if nq[pl]<6 or pd.isna(g.time_since.iloc[0]): continue
    gs=vs[vs.pool==pl]
    def mat(gg):
        return gg.pivot_table(index='quadrat_id',columns='species',values='percent_cover',aggfunc='sum',fill_value=0).reindex(g.quadrat_id.unique(),fill_value=0).values
    M=mat(gs)
    if M.shape[1]<1: continue
    h,S,m=rare_units(M,nQ); gn=gs[gs.type=='native']; hn=rare_units(mat(gn),nQ)[0] if gn.species.nunique()>0 else np.nan
    vp.append((pl,g.location.iloc[0],g.time_since.iloc[0],h,S,hn,m)); rows.append(('vernal_pools',pl,g.location.iloc[0],g.time_since.iloc[0],h,S,hn,m))
vp=pd.DataFrame(vp,columns=['pool','loc','age','H','S','Hn','M']); print('pools used',len(vp),'rarefied to',nQ,'quadrats; ages',sorted(vp.age.unique()))
res.append(('S2 vernal pools: slope of H per decade since restoration (bits)',len(vp),*[10*x for x in boot_slope(vp.age,vp.H)]))
res.append(('S2 vernal pools: slope of richness per decade (species)',len(vp),*[10*x for x in boot_slope(vp.age,vp.S)]))
q=vp.dropna(subset=['Hn']); res.append(('S2 vernal pools: slope of native-only H per decade (bits)',len(q),*[10*x for x in boot_slope(q.age,q.Hn)]))
# ---------- D6 Nachusa
na=pd.read_csv(f'{C}/5507748/Nachusa_veg_transect_data1994_2016.csv',encoding='latin-1',low_memory=False); na=na[na.cover_value>0]
tv=[]
for (tr,y),g in na.groupby(['Transect','Sample_Year']):
    M=(g.pivot_table(index='Quadrat',columns='Scientific_Name',values='cover_value',aggfunc='size',fill_value=0).values>0).astype(float)
    if M.shape[0]<10: continue
    h,S,_=rare_units(M,10,binary=True); tv.append((tr,g.Unit.iloc[0],y,h,S))
tv=pd.DataFrame(tv,columns=['tr','unit','year','H','S']); ok=tv.groupby('tr').year.nunique(); tv=tv[tv.tr.isin(ok[ok>=3].index)]
sl=tv.groupby('tr').apply(lambda g: pd.Series({'unit':g.unit.iloc[0],'slopeH':10*np.polyfit(g.year,g.H,1)[0],'slopeS':10*np.polyfit(g.year,g.S,1)[0],'n':len(g)})); sl['planting']=sl.unit.str.contains('planting',case=False)
print(sl.round(3).to_string())
for tr,g in sl.iterrows(): rows.append(('nachusa',tr,'planting' if g.planting else 'other',np.nan,g.slopeH,g.slopeS,np.nan,np.nan))
a=sl[sl.planting].slopeH.values; c=sl[~sl.planting].slopeH.values
bs=[rng.choice(a,len(a)).mean()-rng.choice(c,len(c)).mean() for _ in range(NB)]
res.append(('S3 Nachusa: H slope per decade, plantings - other transects (bits; descriptive)',len(sl),a.mean()-c.mean(),*np.percentile(bs,[2.5,97.5])))
res.append(('S3 Nachusa: H slope per decade in plantings alone (bits)',len(a),*boot_mean(a)))
R=pd.DataFrame(res,columns=['test','n','estimate','lo95','hi95']); R.to_csv('restore_test_results.csv',index=False)
pd.DataFrame(rows,columns=['dataset','unit','label','age_years','H_bits_or_slope','richness_or_slope','H_native_bits','modes']).to_csv('restore_site_values.csv',index=False)
pd.set_option('display.width',200,'display.max_colwidth',90); print(R.round(3).to_string())
