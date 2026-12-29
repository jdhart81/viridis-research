import pandas as pd, numpy as np, warnings; warnings.filterwarnings('ignore')
C='/root/claude-science-work/claude-042486f3/.cache/restore'
rng=np.random.default_rng(20261229); ND=200; NB=4000
def Hbits(c):
    c=np.asarray(c,float); c=c[c>0]; p=c/c.sum(); return float(-(p*np.log2(p)).sum()) if len(c) else np.nan
def rare_ind(counts,N):   # counts: integer vector; subsample N individuals without replacement
    counts=np.asarray(counts).astype(int); hs=[];ss=[]
    for _ in range(ND):
        x=rng.multivariate_hypergeometric(counts,N); hs.append(Hbits(x)); ss.append((x>0).sum())
    return np.mean(hs),np.mean(ss)
def rare_units(M,n,binary=False):  # M: units x species matrix; choose n units, sum
    hs=[];ss=[];ms=[]
    for _ in range(ND):
        idx=rng.choice(M.shape[0],n,replace=False); X=M[idx]; x=(X>0).sum(0) if binary else X.sum(0)
        hs.append(Hbits(x)); ss.append((x>0).sum())
        Cc=np.cov((X>0).astype(float) if binary else X,rowvar=False); t=np.trace(Cc); ms.append(t*t/np.sum(Cc*Cc) if t>0 else np.nan)
    return np.mean(hs),np.mean(ss),np.nanmean(ms)
def boot_mean(x):
    x=np.asarray(x,float); b=rng.choice(x,(NB,len(x))).mean(1); return x.mean(),*np.percentile(b,[2.5,97.5])
def boot_slope(x,y):
    x=np.asarray(x,float);y=np.asarray(y,float); n=len(x); s=np.polyfit(x,y,1)[0]; bs=[]
    for _ in range(NB):
        i=rng.integers(0,n,n)
        if np.ptp(x[i])>0: bs.append(np.polyfit(x[i],y[i],1)[0])
    return s,*np.percentile(bs,[2.5,97.5])
rows=[]; res=[]
# ---------- D1 birds
d=pd.read_csv(f'{C}/5533358/data.csv',encoding='latin-1'); d=d[d.BirdMamm=='Bird'].copy(); d['cnt']=d.Date+'_'+d.StartTime.astype(str)
sp=sorted(d.Species.unique()); out={}
for s,g in d.groupby('Site_ID'):
    M=g.pivot_table(index='cnt',columns='Species',values='Number',aggfunc='sum',fill_value=0).reindex(columns=sp,fill_value=0).values
    h,S,_=rare_units(M,6); out[s]=(g.Site_type.iloc[0],h,S,M.shape[0]); rows.append(('birds',s,g.Site_type.iloc[0],np.nan,h,S,np.nan,np.nan))
bd=pd.DataFrame(out,index=['type','H','S','n']).T; bd['pair']=bd.index.str[:-1]
R=bd[bd.type=='Restored'].set_index('pair'); U=bd[bd.type=='Unrestored'].set_index('pair'); pairs=R.index.intersection(U.index)
dH=(R.loc[pairs,'H']-U.loc[pairs,'H']).astype(float).values; dS=(R.loc[pairs,'S']-U.loc[pairs,'S']).astype(float).values
print('birds: pairs',len(pairs),'counts/site min',bd.n.min()); m=boot_mean(dH); res.append(('P1 birds: H restored - unrestored (bits)',len(pairs),*m))
sh=np.array([(dH*rng.choice([-1,1],len(dH))).mean() for _ in range(2000)]); res.append(('P1 label shuffle middle 95%',len(pairs),0,*np.percentile(sh,[2.5,97.5])))
res.append(('P1 richness restored - unrestored (species)',len(pairs),*boot_mean(dS)))
mu=bd.groupby('type')[['H','S']].apply(lambda x:x.astype(float).mean()); print(mu.round(3).to_string())
print('benchmark position (0=unrestored,1=benchmark):',round((mu.loc['Restored','H']-mu.loc['Unrestored','H'])/(mu.loc['Benchmark','H']-mu.loc['Unrestored','H']),2))
# ---------- D2 Bee Flat
b=pd.read_csv(f'{C}/6562629/BF_Transects_PI_Combined11-22_Tidy.csv',encoding='latin-1',low_memory=False)
t=b[(b['Data.Type']=='T.PI')&b['Native.Non.Native'].isin(['Native','Non-native'])&b.Year.isin([2015,2017,2019])]
n_hits=t.groupby(['Polygon.ID','Year']).size(); N=int(n_hits[n_hits>=30].min()); print('BF: polygon-years',len(n_hits),'dropped <30:',int((n_hits<30).sum()),'rarefy to',N)
nat_hits=t[t['Native.Non.Native']=='Native'].groupby(['Polygon.ID','Year']).size(); Nn=int(nat_hits[nat_hits>=10].min())
pr=[]
for (p,y),g in t.groupby(['Polygon.ID','Year']):
    if len(g)<30: continue
    h,S=rare_ind(g['Species.Code'].value_counts().values,N); gn=g[g['Native.Non.Native']=='Native']
    hn=rare_ind(gn['Species.Code'].value_counts().values,Nn)[0] if len(gn)>=Nn else np.nan
    pr.append((p,y,h,S,hn))
pr=pd.DataFrame(pr,columns=['poly','year','H','S','Hn']).groupby('poly')[['H','S','Hn']].mean()
meta=b.groupby('Polygon.ID').agg(rt=('Restoration.Type','first'),hab=('Habitat',lambda s:s.mode().iloc[0])); pr=pr.join(meta); pr['act']=pr.rt.isin(['FULL','PARTIAL'])
for p,r in pr.iterrows(): rows.append(('sage_scrub',p,r.rt,np.nan,r.H,r.S,r.Hn,np.nan))
print(pr.groupby(['hab','act']).agg(n=('H','size'),H=('H','mean'),S=('S','mean'),Hn=('Hn','mean')).round(3).to_string())
def strat(df,col,lab='act'):
    num=den=0
    for h,g in df.groupby('hab'):
        a=g[g[lab]][col].dropna(); c=g[~g[lab]][col].dropna()
        if len(a) and len(c): w=len(a)*len(c)/(len(a)+len(c)); num+=w*(a.mean()-c.mean()); den+=w
    return num/den
def strat_boot(df,col):
    est=strat(df,col); bs=[]
    for _ in range(NB):
        parts=[g.sample(len(g),replace=True,random_state=int(rng.integers(1e9))) for _,g in df.groupby(['hab','act'])]
        bs.append(strat(pd.concat(parts),col))
    return est,*np.percentile(bs,[2.5,97.5])
res.append(('P2 sage scrub: H active - not active (bits)',len(pr),*strat_boot(pr,'H')))
sh=[]
for _ in range(2000):
    q=pr.copy(); q['act']=q.groupby('hab')['act'].transform(lambda s:rng.permutation(s.values)); sh.append(strat(q,'H'))
res.append(('P2 label shuffle middle 95%',len(pr),0,*np.percentile(sh,[2.5,97.5])))
res.append(('P2 richness active - not active (species)',len(pr),*strat_boot(pr,'S')))
res.append(('P2 native-only H active - not active (bits)',int(pr.Hn.notna().sum()),*strat_boot(pr,'Hn')))
# post-fire
p=pd.read_csv(f'{C}/6562629/PFR_PI_Combined21-22_Tidy.csv',encoding='latin-1'); p=p[p['Native.Non.Native'].isin(['Native','Non-native'])]
k=p.groupby(['Year','Sample','Restoration.Status']).size(); Np=int(k[k>=15].min()); pf=[]
for (y,s,rs),g in p.groupby(['Year','Sample','Restoration.Status']):
    if len(g)>=15: pf.append((rs,rare_ind(g['Species.Code'].value_counts().values,Np)[0]))
pf=pd.DataFrame(pf,columns=['rs','H']); print('post-fire samples',pf.groupby('rs').H.agg(['size','mean']).round(3).to_dict('index'))
a=pf[pf.rs=='Restored'].H.values; c=pf[pf.rs=='Degraded'].H.values
bs=[rng.choice(a,len(a)).mean()-rng.choice(c,len(c)).mean() for _ in range(NB)]; res.append(('Post-fire sage scrub: H restored - degraded (bits; samples, same canyon)',len(a)+len(c),a.mean()-c.mean(),*np.percentile(bs,[2.5,97.5])))
pd.DataFrame(rows,columns=['dataset','unit','label','age','H_bits','richness','H_native','modes']).to_pickle(f'{C}/rows_part1.pkl')
pd.DataFrame(res,columns=['test','n','estimate','lo95','hi95']).to_pickle(f'{C}/res_part1.pkl')
print(pd.DataFrame(res,columns=['test','n','estimate','lo95','hi95']).round(3).to_string())
