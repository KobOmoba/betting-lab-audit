exec(open('markets_test.py').read().split("era=np.where")[0])
era=np.where(D.date>='2025-07-01','new','old'); fo=np.minimum(D.odd_1,D.odd_2)
T=D.hg+D.ag
for name,y,bins in [('dog not lose by 3+',fg-dg<3,[1.4,1.5,1.6,1.8,2.0,2.4,3.0,6]),('fav 1X & Over 1.5',(fg>=dg)&(T>=2),[1.0,1.08,1.12,1.15,1.20,1.25])]:
    t=pd.DataFrame(dict(y=y.astype(float),b=pd.cut(fo,bins),era=era,yr=D.date.dt.year))
    print(name); print(t.groupby(['b','era'],observed=True).y.agg(['size','mean']).unstack().round(3))
    print(t[t.b.notna()].groupby(['b','yr'],observed=True).y.mean().unstack().round(2).iloc[:, -5:])
