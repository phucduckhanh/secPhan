# s11: bộ lọc xu hướng NHANH hơn (bắt đảo chiều sớm hơn) cho khung quyết định 1 giờ / 4 giờ
import lib2; lib2.REVX[0]=True
from lib2 import *
import numpy as np, pandas as pd
from s1 import supertrend
for a in ['xau','btc']:
  for tf in ['h1','h4']:
    df=load(a,tf); d1=load(a,'d1'); h4=load(a,'h4')
    if a=='btc': df=df[df.index>='2018-06-01']
    st=supertrend(df,10,3); fl=np.sign(st.diff().fillna(0)).values
    def emaF(src,n): return htf(df,src,np.sign(src.close-ema(src.close,n))).values
    F={'D EMA50 (gốc)':emaF(d1,50),'D EMA20':emaF(d1,20),'D EMA10':emaF(d1,10),
       'D Supertrend':htf(df,d1,supertrend(d1,10,3)).values}
    if tf=='h1':
        F['4h EMA50']=emaF(h4,50); F['4h Supertrend']=htf(df,h4,supertrend(h4,10,3)).values
        F['4h EMA50 & D EMA20 (một trong hai)']=np.where(emaF(h4,50)==emaF(d1,20),emaF(d1,20),0)
    print('=====',a,tf)
    for k,f in F.items():
        print(sp(bt(df,a,np.where(f==fl,fl,0),stop_atr=3,exit_sig=fl),k))
