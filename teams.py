import pandas as pd, glob, numpy as np
fr=[]
for f in glob.glob('data/*.csv'):
    lg,s=f.split('/')[-1][:-4].split('_')
    d=pd.read_csv(f,encoding='latin1',on_bad_lines='skip').dropna(subset=['FTHG'])
    d['Lg'],d['S']=lg,s; fr.append(d)
d=pd.concat(fr,ignore_index=True)
d['T']=d.FTHG+d.FTAG; d['C']=d.HC+d.AC
o=d.get('PC>2.5').fillna(d.get('AvgC>2.5')) if 'PC>2.5' in d else d['AvgC>2.5']
d['O25']=o; d['O15']=None
rows=[]
for side,t,g,c in [('H','HomeTeam','FTHG','HC'),('A','AwayTeam','FTAG','AC')]:
    x=d[['Lg','S',t,g,c,'T','C','O25','Date']].rename(columns={t:'Team',g:'G',c:'TC'}); rows.append(x)
m=pd.concat(rows)
# walk-forward: pick teams from previous season, bet over2.5 in their games next season
seasons=sorted(m.S.unique()); res=[]
for i in range(1,len(seasons)):
    prev=m[m.S==seasons[i-1]].groupby(['Lg','Team']).agg(o25=('T',lambda v:(v>2.5).mean()),sc=('G',lambda v:(v>0).mean()),n=('T','size'))
    picks=prev[(prev.o25>=0.65)&(prev.n>=30)].index
    cur=m[m.S==seasons[i]].set_index(['Lg','Team'])
    b=cur[cur.index.isin(picks)].dropna(subset=['O25'])
    win=(b['T']>2.5); pnl=np.where(win,b.O25-1,-1)
    res.append((seasons[i],len(picks),len(b),win.mean(),pnl.mean()))
print('season picks bets hit roi'); [print(r) for r in res]
cur=m[m.S=='2627'].groupby(['Lg','Team']).agg(n=('T','size'),scored=('G',lambda v:(v>0).mean()),o15=('T',lambda v:(v>1.5).mean()),o25=('T',lambda v:(v>2.5).mean()),corners=('TC','mean'),matchC=('C','mean'))
last=m[m.S=='2526'].groupby(['Lg','Team']).agg(n=('T','size'),scored=('G',lambda v:(v>0).mean()),o15=('T',lambda v:(v>1.5).mean()),o25=('T',lambda v:(v>2.5).mean()),corners=('TC','mean'),matchC=('C','mean'))
pd.set_option('display.width',200)
print('\nLAST SEASON top o25'); print(last.sort_values('o25',ascending=False).head(15).round(2))
print('\nLAST SEASON top corners'); print(last.sort_values('corners',ascending=False).head(12).round(2))
print('\nTHIS SEASON top o25'); print(cur[cur.n>=8].sort_values('o25',ascending=False).head(12).round(2))
print('\nTHIS SEASON top corners'); print(cur[cur.n>=8].sort_values('corners',ascending=False).head(10).round(2))
