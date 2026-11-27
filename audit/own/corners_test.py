import pandas as pd, numpy as np, glob
fs=glob.glob('data_hist/*.csv')+glob.glob('data2/*.csv')
d=pd.concat([pd.read_csv(f,usecols=lambda c:c in('Div','Date','HomeTeam','AwayTeam','HC','AC','FTHG','FTAG','B365H','B365A'),encoding='latin1') for f in fs],ignore_index=True)
d=d.dropna(subset=['HC','AC','HomeTeam']); d['Date']=pd.to_datetime(d.Date,dayfirst=True,errors='coerce'); d=d.dropna(subset=['Date']).sort_values('Date').drop_duplicates(['Date','HomeTeam','AwayTeam']).reset_index(drop=True)
d['TC']=d.HC+d.AC; d['gid']=d.index
L=pd.concat([pd.DataFrame(dict(gid=d.gid,team=d.HomeTeam,T=d.TC,cf=d.HC,s='h')),pd.DataFrame(dict(gid=d.gid,team=d.AwayTeam,T=d.TC,cf=d.AC,s='a'))]).sort_values('gid')
for line in (7.5,8.5,9.5):
    L[f'o{line}']=(L['T']>line).astype(float); L[f'b{line}']=L.groupby('team')[f'o{line}'].transform(lambda s:s.shift().rolling(20,min_periods=10).mean())
H=L[L.s=='h'].set_index('gid').reindex(d.index); A=L[L.s=='a'].set_index('gid').reindex(d.index)
era=np.where(d.Date>='2024-07-01','new','old')
for line in (7.5,8.5,9.5):
    b=(H[f'b{line}']+A[f'b{line}'])/2; y=d['TC']>line
    t=pd.DataFrame(dict(y=y,band=pd.cut(b,[0,.7,.8,.85,.9,1.01]),era=era)).dropna()
    print('Match corners Over',line); print(t.groupby(['band','era'],observed=True).y.agg(['size','mean']).unstack().round(3))
print(len(d), d.Date.min().date(), d.Date.max().date())
