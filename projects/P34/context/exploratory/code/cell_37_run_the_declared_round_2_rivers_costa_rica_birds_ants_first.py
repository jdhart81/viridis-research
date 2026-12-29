import re
rng=np.random.default_rng(2026122902); res2=[]; rows2=[]
def bm(x):
    x=np.asarray(x,float); b=rng.choice(x,(NB,len(x))).mean(1); return x.mean(),np.percentile(b,2.5),np.percentile(b,97.5),b.std()
# ---- rivers
x=pd.read_excel(f'{C}/4995012/Hering_etal_JAPPL_2015_Data.xlsx',sheet_name=None); per=[]
for grp in ['Fish','Benthic invertebrates','Aquatic Macrophytes','Ground Beetles']:
    df=x[grp]; seen={}
    for c in df.columns[1:]:
        m=re.match(r'^([A-Z]{2})_([DR])(\d)',str(c))
        if not m: print('unparsed',grp,c); continue
        key=(m.group(1),m.group(2),m.group(3))
        if key in seen: key=(m.group(1),m.group(2),str(int(m.group(3))+1))   # repeated header = the region's second river
        seen[key]=Hbits(pd.to_numeric(df[c],errors='coerce').fillna(0).clip(lower=0).values)
    for (reg,t,n),h in seen.items():
        if t=='R' and (reg,'D',n) in seen and not np.isnan(h) and not np.isnan(seen[(reg,'D',n)]): per.append((grp,reg+n,h,seen[(reg,'D',n)]))
per=pd.DataFrame(per,columns=['group','river','H_R','H_D']); per['d']=per.H_R-per.H_D
for g,q in per.groupby('group'):
    e=bm(q.d); res2.append((f'Rivers, {g}: H restored - degraded (bits)',len(q),*e[:3]))
riv=per.groupby('river').d.mean(); e_r=bm(riv.values); res2.append(('STUDY rivers (one value per river): H restored - degraded (bits)',len(riv),*e_r[:3]))
for _,q in per.iterrows(): rows2.append(('rivers_'+q.group,q.river,'pair',q.H_R,q.H_D,q.d))
# ---- Costa Rica birds
o=pd.read_csv(f'{C}/4731130/Observations.csv',encoding='latin-1'); o=o[o.site!='RS']
hh=o.groupby(['site','treat']).apply(lambda g: Hbits(g.groupby('code').abun.sum().values)).unstack()
dI=((hh.I+hh.P)/2-hh.C).dropna(); e_b=bm(dI.values); res2.append(('STUDY Costa Rica birds: H planted - control (bits; randomised)',len(dI),*e_b[:3]))
res2.append(('  birds: tree islands - control',len(hh),*bm((hh.I-hh.C).values)[:3])); res2.append(('  birds: plantation - control',len(hh),*bm((hh.P-hh.C).values)[:3]))
for s,q in hh.iterrows(): rows2.append(('cr_birds',s,'site',(q.I+q.P)/2,q.C,(q.I+q.P)/2-q.C))
# ---- ants
a=pd.read_excel(f'{C}/5012595/Ant data for EE paper and Dryad.xlsx',sheet_name=0); a.columns=['site','sp','pa','occ','ntraps','age','cls','freq','fg']
a=a[a.occ.fillna(0)>0]; an=[]
for s,g in a.groupby('site'):
    nt=int(g.ntraps.iloc[0]); occ=g.occ.astype(int).values
    hs=[Hbits(rng.hypergeometric(occ,nt-occ,32)) for _ in range(200)]; an.append((s,int(g.cls.iloc[0]),g.age.iloc[0],np.mean(hs)))
an=pd.DataFrame(an,columns=['site','cls','age','H']); print('ant sites by class',an.cls.value_counts().sort_index().to_dict(), 'mean H',an.groupby(an.cls.map(lambda c:'pasture' if c==0 else 'rainforest' if c==5 else 'replanted')).H.mean().round(3).to_dict())
R_=an[an.cls.between(1,4)].H.values; U_=an[an.cls==0].H.values
bs=np.array([rng.choice(R_,len(R_)).mean()-rng.choice(U_,len(U_)).mean() for _ in range(NB)]); e_a=(R_.mean()-U_.mean(),np.percentile(bs,2.5),np.percentile(bs,97.5),bs.std())
res2.append(('STUDY rainforest ants: H replanted - pasture (bits)',len(R_)+len(U_),*e_a[:3]))
rp=an[an.cls.between(1,4)]; res2.append(('  ants: slope of H per decade since planting',len(rp),*[10*v for v in boot_slope(rp.age,rp.H)]))
RF=an[an.cls==5].H.mean(); print('ants position between pasture(0) and rainforest(1):',round((R_.mean()-U_.mean())/(RF-U_.mean()),2))
for _,q in an.iterrows(): rows2.append(('ants',q.site,{0:'pasture',5:'rainforest'}.get(q.cls,'replanted'),q.H,np.nan,np.nan))
# ---- pooled (DerSimonian-Laird)
def dl(est,se):
    est=np.array(est);v=np.array(se)**2;w=1/v; mu=(w*est).sum()/w.sum(); Q=(w*(est-mu)**2).sum(); k=len(est)
    tau2=max(0,(Q-(k-1))/(w.sum()-(w**2).sum()/w.sum())); ws=1/(v+tau2); m=(ws*est).sum()/ws.sum(); s=ws.sum()**-0.5; return m,m-1.96*s,m+1.96*s,tau2
new=[e_r,e_b,e_a]; p=dl([e[0] for e in new],[e[3] for e in new]); res2.append(('PRIMARY pooled over 3 new studies (random effects, bits)',3,*p[:3])); print('tau2',round(p[3],4))
r1=pd.read_csv('restore_test_results.csv').set_index('test'); old=[r1.loc['P1 birds: H restored - unrestored (bits)'],r1.loc['P2 sage scrub: H active - not active (bits)']]
p5=dl([e[0] for e in new]+[o_.estimate for o_ in old],[e[3] for e in new]+[(o_.hi95-o_.lo95)/3.92 for o_ in old]); res2.append(('Pooled over all 5 studies incl. round 1 (random effects, bits)',5,*p5[:3]))
R2=pd.DataFrame(res2,columns=['test','n','estimate','lo95','hi95']); R2.to_csv('restore_round2_results.csv',index=False)
pd.DataFrame(rows2,columns=['dataset','unit','label','H_restored_or_site','H_unrestored','difference']).to_csv('restore_round2_site_values.csv',index=False)
print(R2.round(3).to_string())
