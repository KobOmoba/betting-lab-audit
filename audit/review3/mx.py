# Auditor third review: build walk-forward tables once (points 4, 7). Run from repo root: python3 audit/review3/mx.py
import sys, numpy as np, pandas as pd, pickle
sys.path.insert(0,'.'); sys.path.insert(0,'audit')
import deepen as DP
D,C,P,Cm,Pm,c=DP.build()
print(C.columns.tolist()); print(len(C),len(Cm),len(Pm))
pickle.dump((C[['kind','bot','model','said','won','date']] if 'won' in C else C, Cm, Pm), open('audit/work/mx.pkl','wb'))
