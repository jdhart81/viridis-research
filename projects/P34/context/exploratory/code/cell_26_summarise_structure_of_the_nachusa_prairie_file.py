import pandas as pd, glob, os
C='/root/claude-science-work/claude-042486f3/.cache/restore'
for d in sorted(glob.glob(C+'/*')): print(os.path.basename(d), [(os.path.basename(f), os.path.getsize(f)) for f in glob.glob(d+'/*')])
print(open(glob.glob(C+'/5507748/*README*')[0],encoding='latin-1').read()[900:5444])
n=pd.read_csv(glob.glob(C+'/5507748/*.csv')[0],encoding='latin-1',low_memory=False)
print(n.shape); print(n.dtypes.to_string()); print(n.head(3).to_string())
for c in n.columns:
    if n[c].nunique()<40: print(c, n[c].nunique(), list(n[c].dropna().unique()[:40]))
