exec(open('markets_test.py').read().split("era=np.where")[0])
era=np.where(D.date>='2025-07-01','new','old'); fo=np.minimum(D.odd_1,D.odd_2)
T=D.hg+D.ag; gg=(D.hg>0)&(D.ag>0); cs=(D.hg==0)|(D.ag==0); draw=fg==dg
M={'Fav or Over 2.5':(fg>dg)|(T>2),'Fav or Over 1.5 (not on SB)':(fg>dg)|(T>1),'Fav or GG':(fg>dg)|gg,'Fav or Any Clean Sheet':(fg>dg)|cs,
   'Draw or Under 2.5':draw|(T<3),'Draw or Any Clean Sheet':draw|cs,'Dog or Over 2.5':(dg>fg)|(T>2),'Dog or Under 2.5':(dg>fg)|(T<3),'Fav or Under 2.5':(fg>dg)|(T<3)}
b=pd.cut(fo,[1,1.15,1.25,1.4,1.6,2.0,3.0])
R={}
for n,y in M.items():
    t=pd.DataFrame(dict(y=y.astype(float),b=b,era=era)).dropna()
    R[n]=t.groupby(['b','era'],observed=True).y.mean().unstack().min(axis=1).round(3)
print(pd.DataFrame(R).T.to_string())
