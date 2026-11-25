# Auditor third review: correlation CIs, two-witness CIs, full market x price-band matrix (points 4, 7). Run after mx.py
import sys, numpy as np, pandas as pd, pickle
sys.path.insert(0,'.'); sys.path.insert(0,'audit')
from deepen import mk_of
C,Cm,Pm=pickle.load(open('audit/work/mx.pkl','rb'))
rng=np.random.default_rng(7)
def dboot(df,stat,n=400):
    g=df.groupby(df.date.dt.to_period('W')).indices; keys=list(g); out=[]
    for _ in range(n):
        idx=np.concatenate([g[keys[i]] for i in rng.integers(0,len(keys),len(keys))]); out.append(stat(df.iloc[idx]))
    out=np.sort(out); return out[int(.025*n)],out[int(.975*n)]
sp=lambda d: d.bot.rank().corr(d.model.rank())
print('== spearman CIs (weekly block bootstrap)')
for k in ['o15','hsc','asc']:
    d=C[C.kind==k]; z=d[(d.bot>=.8)|(d.model>=.8)]; p=d[(d.bot>=.85)&(d.model>=.85)]
    for nm,s in (('either80',z),('both85',p)):
        lo,hi=dboot(s,sp); print(k,nm,len(s),round(sp(s),3),round(lo,3),round(hi,3))
print('== two-witness split, difference CIs')
for k in ['o15','hsc','asc']:
    d=C[C.kind==k]; b=d[(d.bot>=.85)&(d.model>=.85)]; mo=d[(d.model>=.85)&(d.bot<.85)]; bo=d[(d.bot>=.85)&(d.model<.85)]
    for nm,o in (('model only',mo),('bot only',bo)):
        x=pd.concat([b.assign(grp=1),o.assign(grp=0)])
        f=lambda t: t[t.grp==1].won.mean()-t[t.grp==0].won.mean()
        lo,hi=dboot(x,f,300); print(k,'both',len(b),round(b.won.mean(),3),'v',nm,len(o),round(o.won.mean(),3),'diff',round(f(x),3),round(lo,3),round(hi,3))
print('== matrix picks and all judged: kind x fair band, return at fair close')
B=[(1.0,1.05),(1.05,1.15),(1.15,1.3),(1.3,1.5),(1.5,2.0),(2.0,99)]
for nm,T in (('PICKS',Pm),('ALL',Cm)):
    T=T.assign(fp=1/T.market, r=T.won/T.market-1)
    for k in sorted(T.kind.unique()):
        for lo,hi in B:
            s=T[(T.kind==k)&(T.market>=1/hi)&(T.market<1/lo)] if False else T[(T.kind==k)&(T.fp>=lo)&(T.fp<hi)]
            if len(s)<30: continue
            m=s.r.mean(); se=s.r.std()/np.sqrt(len(s))
            print(nm,k,f'{lo}-{hi}',len(s),f'{s.said.mean():.3f}',f'{s.market.mean():.3f}',f'{s.won.mean():.3f}',f'{m:+.4f}',f'{m-1.96*se:+.4f}',f'{m+1.96*se:+.4f}')
