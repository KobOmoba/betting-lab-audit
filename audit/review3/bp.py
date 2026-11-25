# Auditor third review: best price v sharp fair, with outcomes (point 2). Run from repo root: python3 audit/review3/bp.py
import glob, os, numpy as np, pandas as pd
rows=[]
for f in sorted(glob.glob('data_hist/*.csv')+glob.glob('data2/*.csv')):
    try: x=pd.read_csv(f,encoding='latin-1',on_bad_lines='skip',low_memory=False)
    except Exception: continue
    need=['PSCH','PSCD','PSCA','MaxCH','MaxCA','AvgCH','AvgCA']
    if not all(n in x for n in need): continue
    if 'FTR' not in x and 'Res' not in x: continue
    res=x['FTR'] if 'FTR' in x else x['Res']
    lg=x['Div'] if 'Div' in x else x.get('League', os.path.basename(f))
    dt=pd.to_datetime(x['Date'],dayfirst=True,errors='coerce')
    y=x[need].apply(pd.to_numeric,errors='coerce')
    ok=y.notna().all(1)&res.isin(['H','D','A'])&dt.notna()
    y,res,lg,dt=y[ok],res[ok],pd.Series(lg)[ok] if not isinstance(lg,str) else lg,dt[ok]
    inv=1/y[['PSCH','PSCD','PSCA']].values; fair=inv/inv.sum(1,keepdims=True)
    for side,mc,ac,j,r in (('home','MaxCH','AvgCH',0,'H'),('away','MaxCA','AvgCA',2,'A')):
        q=fair[:,j]; z=q>=.80
        rows.append(pd.DataFrame(dict(file=os.path.basename(f),lg=np.asarray(lg)[z] if not isinstance(lg,str) else lg,date=dt.values[z],side=side,q=q[z],best=y[mc].values[z],avg=y[ac].values[z],pin=y[['PSCH','PSCD','PSCA']].values[z,j],won=(res.values[z]==r))))
E=pd.concat(rows); E=E.drop_duplicates(['date','lg','side','q'])
E['ev']=E.best*E.q-1; E['beat']=E.ev>0
def boot(v,n=2000):
    rng=np.random.default_rng(5); v=np.asarray(v); b=np.sort([v[rng.integers(0,len(v),len(v))].mean() for _ in range(n)]); return b[int(.025*n)],b[int(.975*n)]
print('legs',len(E), E.date.min(),E.date.max())
for name,s in (('all fav>=80',E),('beat',E[E.beat]),('beat >=2%',E[E.ev>=.02]),('not beat',E[~E.beat])):
    r=(s.won*s.best-1); lo,hi=boot(r)
    print(f"{name}: n={len(s)} share={len(s)/len(E):.1%} fair={s.q.mean():.3f} won={s.won.mean():.3f} ROI@max={r.mean():+.2%} [{lo:+.2%},{hi:+.2%}] ROI@avg={(s.won*s.avg-1).mean():+.2%} ROI@pin={(s.won*s.pin-1).mean():+.2%} max/avg={(s.best/s.avg).mean():.3f}")
s=E[E.beat]
print(s.groupby('side').agg(n=('q','size'),won=('won','mean'),q=('q','mean')))
print('share beat by side', E.groupby('side').beat.mean())
s=s.assign(yr=pd.to_datetime(s.date).dt.year)
print(s.groupby('yr').apply(lambda t: pd.Series(dict(n=len(t),won=t.won.mean(),q=t.q.mean(),roi=(t.won*t.best-1).mean()))))
print('share beat by year', E.assign(yr=pd.to_datetime(E.date).dt.year).groupby('yr').beat.mean().round(3).to_dict())
print('max/avg ratio when beat: median',(s.best/s.avg).median(),'p90',(s.best/s.avg).quantile(.9))
print('top leagues of beat', s.lg.value_counts().head(10).to_dict())
E.to_pickle('audit/work/E.pkl')
