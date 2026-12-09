# s12: dò tham số. Tối ưu trên IS (<2024), kiểm trên OOS (>=2024)
import lib2; lib2.REVX[0]=True
from lib2 import *
import numpy as np, pandas as pd, itertools, sys, time
from s1 import supertrend
rows=[]
for a in ['xau','btc']:
  d1=load(a,'d1')
  for tf in ['h1','h4']:
    df=load(a,tf)
    if a=='btc': df=df[df.index>='2018-06-01']
    filt={n:htf(df,d1,np.sign(d1.close-ema(d1.close,n))).values for n in [20,50,100,200]}
    filt[0]=np.zeros(len(df))
    for L,F in itertools.product([7,10,14,20],[2,2.5,3,3.5,4]):
      st=supertrend(df,L,F); fl=np.sign(st.diff().fillna(0)).values
      for n in [0,20,50,100,200]:
        sig=np.where((fl!=0)&((filt[n]==fl)|(n==0)),fl,0)
        for sl in [2,3,4,6]:
          t=bt(df,a,sig,stop_atr=sl,exit_sig=fl)
          for per,m in [('IS',t.t<'2024-01-01'),('OOS',t.t>='2024-01-01')]:
            x=t[m]; R=x.R
            if len(x)<5: continue
            eq=R.cumsum(); dd=(eq.cummax()-eq).max(); yrs=max(0.5,(x.t.iloc[-1]-x.t.iloc[0]).days/365.25)
            rows.append(dict(a=a,tf=tf,L=L,F=F,ema=n,sl=sl,per=per,n=len(x),npy=len(x)/yrs,E=R.mean(),S=R.sum(),Spy=R.sum()/yrs,DD=dd,W=(R>0).mean()))
      print(a,tf,L,F,time.strftime('%X'),flush=True)
pd.DataFrame(rows).to_pickle('s12.pkl')
