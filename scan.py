"""Find high-scoring teams across ~36 leagues and pick this weekend's Over 1.5 / 2.5 paper bets."""
import pandas as pd, glob, sys, datetime as dt
def rd(f):
    d=pd.read_csv(f,encoding='latin1',on_bad_lines='skip')
    d.columns=[c.strip('﻿') for c in d.columns]
    if 'Home' in d.columns: d=d.rename(columns={'Home':'HomeTeam','Away':'AwayTeam','HG':'FTHG','AG':'FTAG','League':'Div'})
    if 'Country' in d.columns and 'Div' not in d.columns: d['Div']=d['Country']
    if 'Div' not in d.columns: d['Div']=f.split('/')[-1].split('_')[0].replace('.csv','')
    return d
d=pd.concat([rd(f) for f in glob.glob('data2/*.csv')],ignore_index=True).dropna(subset=['FTHG','HomeTeam'])
d['Date']=pd.to_datetime(d.Date,dayfirst=True,errors='coerce'); d=d[d.Date>=pd.Timestamp('2025-07-01')]
d['T']=d.FTHG+d.FTAG
r=pd.concat([d.rename(columns={'HomeTeam':'Team','FTHG':'G'})[['Div','Team','Date','G','T']],
             d.rename(columns={'AwayTeam':'Team','FTAG':'G'})[['Div','Team','Date','G','T']]])
r=r.sort_values('Date').groupby('Team').tail(30)  # last 30 games per team
s=r.groupby('Team').agg(Div=('Div','last'),n=('T','size'),o15=('T',lambda v:(v>1.5).mean()),o25=('T',lambda v:(v>2.5).mean()),scored=('G',lambda v:(v>0).mean()),gpg=('T','mean'))
s=s[s.n>=20]
s.sort_values('o15',ascending=False).round(2).to_csv('team_ratings.csv')
print(f"{len(s)} teams rated from {len(d)} matches\nTOP 25 Over 1.5 teams:")
print(s.sort_values(['o15','gpg'],ascending=False).head(25).round(2).to_string())
# fixtures this weekend
fx=pd.concat([rd('fixtures.csv'),rd('fixtures_new.csv')],ignore_index=True)
fx['Date']=pd.to_datetime(fx.Date,dayfirst=True,errors='coerce')
fx=fx[fx.Date>=pd.Timestamp(dt.date.today())]
rows=[]
for _,f in fx.iterrows():
    h,a=f.HomeTeam,f.AwayTeam
    if h in s.index and a in s.index:
        p15=(s.o15[h]+s.o15[a])/2; p25=(s.o25[h]+s.o25[a])/2
        o=f.get('Avg>2.5'); o=o if pd.notna(o) else f.get('AvgC>2.5')
        rows.append(dict(date=f.Date.date(),div=f.Div,match=f"{h} v {a}",p_o15=round(p15,2),p_o25=round(p25,2),odds_o25=o))
p=pd.DataFrame(rows).sort_values('p_o15',ascending=False)
print("\nTHIS WEEK'S TOP 10 OVER 1.5 PICKS:"); print(p.head(10).to_string(index=False))
p.head(10).assign(market='Over 1.5',stake=1000,result='',pnl='').to_csv(f"paper/picks_{dt.date.today()}.csv",index=False)
