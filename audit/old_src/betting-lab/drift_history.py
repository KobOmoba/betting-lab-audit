import pandas as pd, daily_model as DM, model as MD
led=pd.read_csv('paper/ledger_goals.csv'); led=led[led.result.isin(['W','L'])&(led['div']!='ACCA')].reset_index(drop=True)
allm=MD.load(); names=DM.MD_NAMES(); cache={}; ps=[]
for r in led.itertuples():
    g=allm[allm.league==names.get(r.div,r.div)]; key={0.5:'o05',1.5:'o15',2.5:'o25'}.get(float(r.line)) if str(r.line).replace('.','',1).isdigit() else None
    p=None
    if not g.empty and key:
        k=(r.div,r.date)
        if k not in cache: cache[k]=MD.fit(g,pd.Timestamp(r.date))
        q=MD.probs(cache[k],r.home,r.away); p=q[key] if q else None
    ps.append(p)
led['p']=ps; led=led.dropna(subset=['p']); led['w']=(led.result=='W').astype(float)
print('picks with model match',len(led),'from',led.date.min(),'to',led.date.max())
for d in sorted(led.date.unique()):
    x=led[led.date<=d].tail(30)
    if len(x)>=15: print(d,len(x),f"expected {x.p.mean():.0%} actual {x.w.mean():.0%} gap {100*(x.w.mean()-x.p.mean()):+.0f}")
print('ALL',f"expected {led.p.mean():.1%} actual {led.w.mean():.1%}")
