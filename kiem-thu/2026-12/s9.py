import lib2; lib2.REVX[0]=True
from lib2 import *
import numpy as np, pandas as pd
from s1 import supertrend
for a in ['xau','btc']:
  for tf in ['h1','h4']:
    df=load(a,tf); d1=load(a,'d1')
    if a=='btc': df=df[df.index>='2018-06-01']
    c=df.close.values; A=atr(df).values
    fl=np.sign(supertrend(df,10,3).diff().fillna(0)).values
    dU=(htf(df,d1,(d1.close>ema(d1.close,50)).astype(float))>0.5).values
    dD=(htf(df,d1,(d1.close<ema(d1.close,50)).astype(float))>0.5).values
    base=np.where((fl==1)&dU,1,np.where((fl==-1)&dD,-1,0))
    vr=(df.volume/df.volume.rolling(20).mean()).values
    hh=df.high.rolling(50).max().shift(1).values; ll=df.low.rolling(50).min().shift(1).values
    brk=np.where(base==1,(hh-c)<2*A,np.where(base==-1,(c-ll)<2*A,False))
    sc=(vr>1).astype(int)+brk.astype(int)
    print('=====',a,tf)
    for k,lab in [(2,'MẠNH (khối lượng + gần/vượt đỉnh-đáy 50 nến)'),(1,'VỪA (1 trong 2)'),(0,'YẾU (không có)')]:
        print(sp(bt(df,a,np.where(sc==k,base,0),stop_atr=3,exit_sig=fl),lab))
    print(sp(bt(df,a,np.where(sc>=1,base,0),stop_atr=3,exit_sig=fl),'bỏ YẾU'))
