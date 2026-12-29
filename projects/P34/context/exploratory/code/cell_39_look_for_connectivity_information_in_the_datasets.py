import pandas as pd, numpy as np, re
C='/root/claude-science-work/claude-042486f3/.cache/restore'
t=open(f'{C}/4731130/ReadMe.txt',encoding='latin-1').read(); print(len(t)); 
for m in re.finditer(r'forest cover|landscape|coordinat|latitude|buffer|site\s+code',t,re.I): print(m.start(), t[max(0,m.start()-120):m.start()+260].replace('\n',' ')); print('--')
ll=pd.read_csv(f'{C}/5533358/latlong.csv'); h=pd.read_csv(f'{C}/5533358/habitat_data.csv',encoding='latin-1'); ll=ll.merge(h[['Site_ID','Site_type','Year']],on='Site_ID')
print(ll.groupby('Site_type')[['lat','long']].agg(['min','max']).round(3).to_string()); print('Year (restoration year?)',ll[ll.Site_type=='Restored'].Year.describe()[['min','50%','max']].to_dict())
r=open(f'{C}/5533358/Readme.txt',encoding='latin-1').read() if __import__('os').path.exists(f'{C}/5533358/Readme.txt') else ''
for m in re.finditer(r'habitat_data|Year:|fragment|area|distance',r): print(r[max(0,m.start()-60):m.start()+240].replace('\n',' ')); print('--')
am=pd.read_excel(f'{C}/5012595/Ant data for EE paper and Dryad.xlsx',sheet_name=1); print(list(am.columns)); print(am.iloc[:6,5:].to_string()[:600])
