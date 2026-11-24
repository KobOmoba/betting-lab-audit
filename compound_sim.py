# Compounding simulation (Bayo, 13 Nov 2026): learn gaps on 2012-2020, bet + compound ₦10,000 on 2020-2026. Paper only.
# Usage: python3 compound_sim.py   (results summarised in COMPOUNDING.md)
import glob, os, warnings, pandas as pd, numpy as np
warnings.filterwarnings('ignore')
H=__import__('os').path.dirname(__import__('os').path.abspath(__file__))
rows=[]
for f in glob.glob(f'{H}/data_hist/*.csv')+glob.glob(f'{H}/data2/*.csv'):
    b=os.path.basename(f)
    try: x=pd.read_csv(f,encoding='utf-8-sig',on_bad_lines='skip',low_memory=False)
    except UnicodeDecodeError: x=pd.read_csv(f,encoding='latin-1',on_bad_lines='skip',low_memory=False)
    if b.startswith('new_'):
        x=x.rename(columns={'HG':'FTHG','AG':'FTAG'}); lg=b[4:7]
        H_,D_,A_=x.get('AvgCH'),x.get('AvgCD'),x.get('AvgCA'); O_=U_=None
    else:
        lg=b.split('_')[0]
        def g(a,bb):
            s=x[a] if a in x else pd.Series(np.nan,index=x.index)
            return s.fillna(x[bb]) if bb in x else s
        H_,D_,A_=g('AvgH','BbAvH'),g('AvgD','BbAvD'),g('AvgA','BbAvA'); O_,U_=g('Avg>2.5','BbAv>2.5'),g('Avg<2.5','BbAv<2.5')
    d=pd.DataFrame({'lg':lg,'date':pd.to_datetime(x.Date,dayfirst=True,errors='coerce'),'hg':x.FTHG,'ag':x.FTAG,'oh':H_,'od':D_,'oa':A_,
                    'oo':O_ if O_ is not None else np.nan,'ou':U_ if U_ is not None else np.nan})
    rows.append(d)
x=pd.concat(rows,ignore_index=True)
for c in ['hg','ag','oh','od','oa','oo','ou']: x[c]=pd.to_numeric(x[c],errors='coerce')
x=x.dropna(subset=['date','hg','ag','oh','od','oa']).drop_duplicates(subset=['lg','date','hg','ag','oh']).sort_values('date')
x=x[(x.oh>1)&(x.od>1)&(x.oa>1)]
s=1/x.oh+1/x.od+1/x.oa; ph,pa=(1/x.oh)/s,(1/x.oa)/s
x['gapb']=pd.cut((ph-pa).abs(),[0,.1,.2,.35,.5,1.01],labels=['g0-10','g10-20','g20-35','g35-50','g50+'],right=False)
x['favhome']=ph>=pa
po=(1/x.oo)/((1/x.oo)+(1/x.ou)); x['ob']=pd.cut(po,[0,.4,.5,.6,.7,1.01],labels=['o<40','o40-50','o50-60','o60-70','o70+'],right=False)
# candidate bets per match: market -> (odds, won)
tot=x.hg+x.ag
M={'fav':(np.where(x.favhome,x.oh,x.oa),np.where(x.favhome,x.hg>x.ag,x.ag>x.hg)),
   'dog':(np.where(x.favhome,x.oa,x.oh),np.where(x.favhome,x.ag>x.hg,x.hg>x.ag)),
   'draw':(x.od.values,(x.hg==x.ag).values),
   'over25':(x.oo.values,(tot>2.5).values),'under25':(x.ou.values,(tot<2.5).values)}
TRAIN_END,MID='2020-07-01','2016-07-01'
tr=x.date<TRAIN_END; te=~tr
rules=[]
for mk,(o,w) in M.items():
    df=pd.DataFrame({'lg':x.lg,'b':x.ob if mk in('over25','under25') else x.gapb,'o':o,'w':w.astype(float),'date':x.date}).dropna()
    df=df[(df.o>1.01)&(df.o<15)]
    df['r']=df.w*df.o-1
    t=df[df.date<TRAIN_END]
    for (lg,b),g in t.groupby(['lg','b'],observed=True):
        a,c=g[g.date<MID],g[g.date>=MID]
        if len(g)>=200 and len(a)>=80 and len(c)>=80 and g.r.mean()>0.03 and a.r.mean()>0 and c.r.mean()>0:
            rules.append((mk,lg,b,len(g),g.r.mean()))
print(f'RULES learned from 2012-2020 only: {len(rules)}')
for r in sorted(rules,key=lambda r:-r[4]): print(f'  {r[0]:8s} {r[1]:4s} {r[2]:7s} n={r[3]} train ROI {r[4]:+.1%}')
# test bets 2020-2026
bets=[]
for mk,lg,b,_,_ in rules:
    o,w=M[mk]; key=x.ob if mk in('over25','under25') else x.gapb
    m=te&(x.lg==lg)&(key==b)
    for i in np.where(m)[0]:
        if 1.01<o[i]<15: bets.append((x.date.iloc[i],mk,lg,b,o[i],bool(w[i])))
B=pd.DataFrame(bets,columns=['date','mk','lg','b','odds','win']).sort_values('date')
B['r']=B.win*B.odds-1
print(f'\nTEST 2020-2026 (never seen): {len(B)} bets, hit {B.win.mean():.1%}, avg odds {B.odds.mean():.2f}, flat ROI {B.r.mean():+.2%}')
print(B.groupby('mk').r.agg(['count','mean']).round(3).to_string())
def compound(pct,start=10000,dd_stop=None):
    bank=start; peak=start; mdd=0; path=[]
    for d,g in B.groupby('date'):
        stake=bank*pct
        stake=min(stake, bank/ max(len(g),1))  # never stake more than the bankroll on one day
        bank+= (stake*g.r).sum()
        peak=max(peak,bank); mdd=max(mdd,1-bank/peak); path.append((d,bank))
    return bank,mdd,path
print('\nCOMPOUNDING from ₦10,000 (stake = % of bankroll per bet, reset daily):')
for pct in (0.005,0.01,0.02,0.05):
    bank,mdd,path=compound(pct)
    p=pd.DataFrame(path,columns=['d','b']).set_index('d').b
    yr=p.groupby(p.index.year).last()
    print(f'  {pct:.1%} per bet: final ₦{bank:,.0f}  (x{bank/10000:.1f})  worst drop {mdd:.0%}  | year-end: '+', '.join(f"{y}: ₦{v:,.0f}" for y,v in yr.items()))
# streaks
w=B.win.values; ls=c=0
for v in w:
    c=0 if v else c+1; ls=max(ls,c)
print(f'longest losing streak: {ls} bets')
B.to_csv('/tmp/compound_bets.csv',index=False)

print('\n==== STRICT: rules with training z >= 3 (ROI / standard error) ====')
strict=[]
for mk,(o,w) in M.items():
    df=pd.DataFrame({'lg':x.lg,'b':x.ob if mk in('over25','under25') else x.gapb,'o':o,'w':w.astype(float),'date':x.date}).dropna()
    df=df[(df.o>1.01)&(df.o<15)]; df['r']=df.w*df.o-1
    t=df[df.date<TRAIN_END]
    for (lg,b),g in t.groupby(['lg','b'],observed=True):
        if len(g)>=200:
            z=g.r.mean()/(g.r.std()/np.sqrt(len(g)))
            a,c=g[g.date<MID],g[g.date>=MID]
            if z>=3 and a.r.mean()>0 and c.r.mean()>0: strict.append((mk,lg,b,len(g),g.r.mean(),z))
for r in strict: print(f'  {r[0]} {r[1]} {r[2]} n={r[3]} train ROI {r[4]:+.1%} z={r[5]:.1f}')
keep={(r[0],r[1],r[2]) for r in strict}
S=B[[ (m,l,b) in keep for m,l,b in zip(B.mk,B.lg,B.b)]]
print(f'test bets {len(S)}, flat ROI {S.r.mean():+.2%}' if len(S) else 'no strict rules')
print('\nPer-rule TEST ROI (all 22):')
print(B.groupby(['mk','lg','b'],observed=True).r.agg(['count','mean']).sort_values('mean').round(3).to_string())

print('\n==== HINDSIGHT case: Serie B even-game draws (gap<35%), 2020-2026 ====')
m=te&(x.lg=='I2')&(x.gapb.isin(['g0-10','g10-20','g20-35']))
SB=pd.DataFrame({'date':x.date[m],'odds':x.od[m],'win':(x.hg==x.ag)[m]}).sort_values('date'); SB['r']=SB.win*SB.odds-1
print(f'bets {len(SB)} (~{len(SB)/6:.0f}/season), hit {SB.win.mean():.1%}, avg odds {SB.odds.mean():.2f}, flat ROI {SB.r.mean():+.1%}')
B=SB
for pct in (0.01,0.02,0.05,0.10):
    bank,mdd,path=compound(pct)
    p=pd.DataFrame(path,columns=['d','b']).set_index('d').b; yr=p.groupby(p.index.year).last()
    print(f'  {pct:.0%} per bet: final ₦{bank:,.0f} (x{bank/10000:.1f}) worst drop {mdd:.0%} | '+', '.join(f"{y}: ₦{v:,.0f}" for y,v in yr.items()))
w=SB.win.values; ls=c=0
for v in w: c=0 if v else c+1; ls=max(ls,c)
print('longest losing streak',ls)
