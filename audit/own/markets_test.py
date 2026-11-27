import pandas as pd, numpy as np, world_green as W
D=W.data().dropna(subset=['hg','ag','odd_1','odd_2']).copy(); D['date']=pd.to_datetime(D.date,dayfirst=True,errors='coerce'); D=D.dropna(subset=['date']).sort_values('date').reset_index(drop=True); D['gid']=D.index
L=pd.concat([pd.DataFrame(dict(gid=D.gid,date=D.date,comp=D.comp,team=D.home,gf=D.hg,ga=D.ag,side='h')),
             pd.DataFrame(dict(gid=D.gid,date=D.date,comp=D.comp,team=D.away,gf=D.ag,ga=D.hg,side='a'))]).sort_values(['date','gid'])
tot=L.gf+L.ga; F={
 'btts':(L.gf>0)&(L.ga>0),'w':L.gf>L.ga,'l':L.gf<L.ga,'w2':L.gf-L.ga>=2,'l2':L.ga-L.gf>=2,'l3':L.ga-L.gf>=3,'w3':L.gf-L.ga>=3,
 'w_o15':(L.gf>L.ga)&(tot>=2),'l_o15':(L.gf<L.ga)&(tot>=2),'w_u45':(L.gf>L.ga)&(tot<=4),'l_u45':(L.gf<L.ga)&(tot<=4),
 'w_u55':(L.gf>L.ga)&(tot<=5),'l_u55':(L.gf<L.ga)&(tot<=5),'w_ng':(L.gf>L.ga)&(L.ga==0),'l_ng':(L.gf<L.ga)&(L.gf==0),
 'nl_o15':(L.gf>=L.ga)&(tot>=2),'nw_o15':(L.gf<=L.ga)&(tot>=2),'nl_u45':(L.gf>=L.ga)&(tot<=4),'nw_u45':(L.gf<=L.ga)&(tot<=4),
 'nl_btts':(L.gf>=L.ga)&(L.gf>0)&(L.ga>0),'nw_btts':(L.gf<=L.ga)&(L.gf>0)&(L.ga>0),'w_btts':(L.gf>L.ga)&(L.ga>0),'l_btts':(L.gf<L.ga)&(L.gf>0)}
for k,v in F.items():
    L[k]=v.astype(float); L[k]=L.groupby(['comp','team'])[k].transform(lambda s:s.shift().rolling(30,min_periods=20).mean())
D=D.set_index('gid'); cols=list(F); H=L[L.side=='h'].set_index('gid')[cols].reindex(D.index); A=L[L.side=='a'].set_index('gid')[cols].reindex(D.index)
hf=D.odd_1<=D.odd_2
m=np.repeat(hf.values[:,None],len(cols),1); Fv=H.where(m,A); Dg=A.where(m,H)   # favourite / underdog rows
fg=np.where(hf,D.hg,D.ag); dg=np.where(hf,D.ag,D.hg); T=D.hg+D.ag
M={ # name: (bot estimate, outcome)
 'Both teams score (GG)':((H.btts+A.btts)/2,(D.hg>0)&(D.ag>0)),
 'Both teams do NOT score (NG)':(1-(H.btts+A.btts)/2,~((D.hg>0)&(D.ag>0))),
 'Fav win by 2+ (handicap fav -1)':((Fv.w2+Dg.l2)/2,fg-dg>=2),
 'Underdog not lose by 2+ (handicap dog +2... "2")':(1-(Fv.w2+Dg.l2)/2,fg-dg<2),
 'Underdog not lose by 3+ (handicap dog +3)':(1-(Fv.w3+Dg.l3)/2,fg-dg<3),
 'Fav win & Over 1.5':((Fv.w_o15+Dg.l_o15)/2,(fg>dg)&(T>=2)),
 'Fav win & Under 4.5':((Fv.w_u45+Dg.l_u45)/2,(fg>dg)&(T<=4)),
 'Fav win & Under 5.5':((Fv.w_u55+Dg.l_u55)/2,(fg>dg)&(T<=5)),
 'Fav win & NG':((Fv.w_ng+Dg.l_ng)/2,(fg>dg)&(dg==0)),
 'Fav win & GG':((Fv.w_btts+Dg.l_btts)/2,(fg>dg)&(dg>0)),
 'Fav win-or-draw & Over 1.5':((Fv.nl_o15+Dg.nw_o15)/2,(fg>=dg)&(T>=2)),
 'Fav win-or-draw & Under 4.5':((Fv.nl_u45+Dg.nw_u45)/2,(fg>=dg)&(T<=4)),
 'Fav win-or-draw & GG':((Fv.nl_btts+Dg.nw_btts)/2,(fg>=dg)&(dg>0)&(fg>0)),
}
era=np.where(D.date>='2025-07-01','new','old'); months_new=(D.date.max()-pd.Timestamp('2025-07-01')).days/30.4
out=[]
for n,(b,y) in M.items():
    for thr in (.85,):
        q=b>=thr
        r=dict(market=n,thr=thr)
        for e in ('old','new'):
            s=q&(era==e); r[f'{e}_n']=int(s.sum()); r[f'{e}_hit']=round(y[s].mean(),3) if s.sum() else None
        r['per_month_new']=round(r['new_n']/months_new,1); out.append(r)
print(pd.DataFrame(out).to_string(index=False))
fo=np.minimum(D.odd_1,D.odd_2); band=pd.cut(fo,[1,1.15,1.25,1.40,1.60,2.0,3.0],right=True)
R={}
for n,(b,y) in M.items():
    t=pd.DataFrame(dict(y=y.astype(float),band=band,era=era)).dropna()
    g=t.groupby(['band','era'],observed=True).y.mean().unstack()
    R[n]=g.min(axis=1).round(3)   # worse era
print(pd.DataFrame(R).T.to_string())
print(pd.Series(band).value_counts().sort_index())
