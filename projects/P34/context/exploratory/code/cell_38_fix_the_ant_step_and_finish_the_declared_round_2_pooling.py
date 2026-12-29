print('ant sites with undefined H:', an[an.H.isna()][['site','cls','age']].to_dict('records'))
g0=a[a.site.isin(an[an.H.isna()].site)]; print(g0.groupby('site').agg(nsp=('sp','nunique'),occ=('occ','sum'),nt=('ntraps','first')).to_string())
rng=np.random.default_rng(2026122903); an=[]; nempty=0
for s,g in a.groupby('site'):
    nt=int(g.ntraps.iloc[0]); occ=g.occ.astype(int).values; hs=[]
    for _ in range(200):
        d_=rng.hypergeometric(occ,nt-occ,32)
        if d_.sum()==0: nempty+=1; hs.append(0.0)      # no ant species detected in the draw: zero bits
        else: hs.append(Hbits(d_))
    an.append((s,int(g.cls.iloc[0]),g.age.iloc[0],np.mean(hs)))
an=pd.DataFrame(an,columns=['site','cls','age','H']); print('empty draws set to 0 bits:',nempty,'of',200*len(an))
lab=an.cls.map(lambda c:'pasture' if c==0 else 'rainforest' if c==5 else 'replanted'); print(an.groupby(lab).H.agg(['size','mean']).round(3).to_dict('index'))
R_=an[an.cls.between(1,4)].H.values; U_=an[an.cls==0].H.values; RF=an[an.cls==5].H.mean()
bs=np.array([rng.choice(R_,len(R_)).mean()-rng.choice(U_,len(U_)).mean() for _ in range(NB)]); e_a=(R_.mean()-U_.mean(),np.percentile(bs,2.5),np.percentile(bs,97.5),bs.std())
print('ants position between pasture(0) and rainforest(1):',round((R_.mean()-U_.mean())/(RF-U_.mean()),2))
res2=[r for r in res2 if 'ants' not in r[0] and 'ooled' not in r[0]]
res2.append(('STUDY rainforest ants: H replanted - pasture (bits)',len(R_)+len(U_),*e_a[:3]))
rp=an[an.cls.between(1,4)]; res2.append(('  ants: slope of H per decade since planting',len(rp),*[10*v for v in boot_slope(rp.age,rp.H)]))
new=[e_r,e_b,e_a]; p=dl([e[0] for e in new],[e[3] for e in new]); res2.append(('PRIMARY pooled over 3 new studies (random effects, bits)',3,*p[:3])); print('tau2',round(p[3],4))
p5=dl([e[0] for e in new]+[o_.estimate for o_ in old],[e[3] for e in new]+[(o_.hi95-o_.lo95)/3.92 for o_ in old]); res2.append(('Pooled over all 5 studies incl. round 1 (random effects, bits)',5,*p5[:3])); print('tau2 all',round(p5[3],4))
rows2=[r for r in rows2 if r[0]!='ants']+[('ants',q.site,{0:'pasture',5:'rainforest'}.get(q.cls,'replanted'),q.H,np.nan,np.nan) for _,q in an.iterrows()]
R2=pd.DataFrame(res2,columns=['test','n','estimate','lo95','hi95']); R2.to_csv('restore_round2_results.csv',index=False)
pd.DataFrame(rows2,columns=['dataset','unit','label','H_restored_or_site','H_unrestored','difference']).to_csv('restore_round2_site_values.csv',index=False)
print(R2.round(3).to_string())
