import lib2; lib2.REVX[0]=True
from lib2 import *
import numpy as np, pandas as pd
from s1 import supertrend
for a in ['xau','btc']:
  for tf in ['h1','h4']:
    df=load(a,tf); d1=load(a,'d1')
    if a=='btc': df=df[df.index>='2018-06-01']
    c=df.close; A=atr(df)
    fl=np.sign(supertrend(df,10,3).diff().fillna(0)).values
    dU=(htf(df,d1,(d1.close>ema(d1.close,50)).astype(float))>0.5).values
    dD=(htf(df,d1,(d1.close<ema(d1.close,50)).astype(float))>0.5).values
    base=np.where((fl==1)&dU,1,np.where((fl==-1)&dD,-1,0))
    v=df.volume; vr=(v/v.rolling(20).mean()).values
    print('=====',a,tf,'vol>0 frac',(v>0).mean().round(2))
    def run(s,lab): print(sp(bt(df,a,s,stop_atr=3,exit_sig=fl),lab))
    run(base,'gốc')
    for k in [1.0,1.5]:
        run(np.where(vr>k,base,0),f'khối lượng > {k}x TB20')
        run(np.where(vr<=k,base,0),f'khối lượng <= {k}x TB20')
    for N in [50,100]:
        hh=df.high.rolling(N).max().shift(1).values; ll=df.low.rolling(N).min().shift(1).values
        cv=c.values; av=A.values
        for x in [1,2]:
            near=np.where(base==1,(hh-cv)<x*av,np.where(base==-1,(cv-ll)<x*av,False))
            run(np.where(~near,base,0),f'tránh cản/hỗ trợ {N} nến <{x}ATR')
            run(np.where(near,base,0),f'chỉ khi sát/vượt cản {N} nến <{x}ATR')
