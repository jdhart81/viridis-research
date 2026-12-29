# Cell 5: Route-total news versus the two proxies (post hoc)
# Exploratory analysis, 2026-12-28. Run in order; cells share files under $CS_WORKDIR/.cache.

print(rk.corr().round(3).loc[['news_route','news_per_native_species'],['intact_share','native_richness','mean_log_abund']])
print(rk[['intact_share','native_richness']].corr().round(3).iloc[0,1])
s2n=sp.dropna(subset=['Vreg']); t=s2n.groupby('rid').Vreg.sum().rename('Vreg_route'); vv=R.merge(t,on='rid')
print('Spearman route-total neighbour-shared change vs richness:',round(vv.Vreg_route.rank().corr(vv.native_richness.rank()),3),' vs intact:',round(vv.Vreg_route.rank().corr(vv.intact_share.rank()),3))
