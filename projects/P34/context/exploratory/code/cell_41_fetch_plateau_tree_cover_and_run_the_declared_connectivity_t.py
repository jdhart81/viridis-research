Rr=6371007.181; x0,y0=float(s['xllcorner']),float(s['yllcorner']); cs=float(cs)
xs=x0+(np.arange(nc)+0.5)*cs; ys=y0+(nr-np.arange(nr)-0.5)*cs; XX,YY=np.meshgrid(xs,ys)
xc=Rr*np.radians(76.945)*np.cos(np.radians(10.335)); yc=Rr*np.radians(10.335); print('grid centre offset from request centre (m):',round(XX.mean()-xc),round(YY.mean()-yc))
def tc(lat,lon,rad=2000):
    x=Rr*np.radians(lon)*np.cos(np.radians(lat)); y=Rr*np.radians(lat); m=(XX-x)**2+(YY-y)**2<=rad**2
    return np.nanmean(G[m]), int(np.isfinite(G[m]).sum())
ll=pd.read_csv(f'{C}/5533358/latlong.csv'); h=pd.read_csv(f'{C}/5533358/habitat_data.csv',encoding='latin-1')[['Site_ID','Site_type']]; ll=ll.merge(h,on='Site_ID')
sv=pd.read_csv(f'{W}/results/restore_site_values.csv'); sv=sv[sv.dataset=='birds'][['unit','H_bits_or_slope']].rename(columns={'unit':'Site_ID','H_bits_or_slope':'H'}); ll=ll.merge(sv,on='Site_ID')
ll[['tc','npx']]=[tc(a,b) for a,b in zip(ll.lat,ll.long)]; print('pixels per 2 km disc min',ll.npx.min(),'max',ll.npx.max(),'sites',len(ll))
B=ll[ll.Site_type=='Benchmark']
def dkm(a,b): return float(np.min(np.hypot((B.lat-a)*111.2,(B.long-b)*111.2*np.cos(np.radians(a)))))
ll['dist']=[dkm(a,b) for a,b in zip(ll.lat,ll.long)]
fr=ll[ll.Site_type!='Benchmark'].copy(); fr['pair']=fr.Site_ID.str[:-1]
pv=fr.pivot(index='pair',columns='Site_type',values=['H','tc','dist']); P=pd.DataFrame({'gain':pv['H']['Restored']-pv['H']['Unrestored'],'tc':pv['tc'].mean(1),'dist':pv['dist'].mean(1),'tc_diff':pv['tc']['Restored']-pv['tc']['Unrestored']}).dropna()
print('pairs',len(P),'| tree cover across pairs: min',round(P.tc.min(),1),'median',round(P.tc.median(),1),'max',round(P.tc.max(),1),'| within-pair cover difference sd',round(P.tc_diff.std(),2),'| distance km range',round(P.dist.min(),2),round(P.dist.max(),2))
print('tree cover by type',ll.groupby('Site_type').tc.mean().round(1).to_dict())
rng=np.random.default_rng(2026122904); NB=4000
def bs_slope(x,y):
    x=np.asarray(x,float);y=np.asarray(y,float);n=len(x); s0=np.polyfit(x,y,1)[0]; b=[]
    for _ in range(NB):
        i=rng.integers(0,n,n)
        if np.ptp(x[i])>0: b.append(np.polyfit(x[i],y[i],1)[0])
    return s0,*np.percentile(b,[2.5,97.5])
def bs_cov(df,xcol):
    def fit(d):
        X=np.c_[np.ones(len(d)),d[xcol],(d.Site_type=='Restored').astype(float)]; return np.linalg.lstsq(X,d.H.values,rcond=None)[0][1]
    s0=fit(df); b=[fit(df.iloc[rng.integers(0,len(df),len(df))]) for _ in range(NB)]; return s0,*np.percentile(b,[2.5,97.5])
res=[('C1 PRIMARY: gain (bits) per 10 points of tree cover within 2 km',len(P),*[10*v for v in bs_slope(P.tc,P.gain)]),
     ('C2: site H (bits) per 10 points of tree cover, type as covariate',len(fr),*[10*v for v in bs_cov(fr,'tc')]),
     ('C1 distance: gain (bits) per km from nearest benchmark point',len(P),*bs_slope(P.dist,P.gain)),
     ('C2 distance: site H (bits) per km from nearest benchmark point, type as covariate',len(fr),*bs_cov(fr,'dist'))]
R=pd.DataFrame(res,columns=['test','n','estimate','lo95','hi95']); R.to_csv('restore_connectivity_results.csv',index=False)
ll.drop(columns='npx').rename(columns={'tc':'tree_cover_2km_pct','dist':'km_to_nearest_benchmark_point','H':'H_bits'}).to_csv('restore_connectivity_site_values.csv',index=False)
pd.set_option('display.width',200,'display.max_colwidth',90); print(R.round(3).to_string()); print('corr gain~tc',round(np.corrcoef(P.tc,P.gain)[0,1],2),'corr H~tc (fragments)',round(np.corrcoef(fr.tc,fr.H)[0,1],2))
