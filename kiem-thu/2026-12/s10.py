# s10: cho phép vào lệnh NGƯỢC xu hướng ngày (EMA50) trong một số điều kiện
import lib2; lib2.REVX[0]=True
from lib2 import *
import numpy as np, pandas as pd
from s1 import supertrend
for a in ['xau','btc']:
  for tf in ['h1','h4']:
    df=load(a,tf); d1=load(a,'d1'); h4=load(a,'h4')
    if a=='btc': df=df[df.index>='2018-06-01']
    c=df.close.values; A=atr(df).values
    st=supertrend(df,10,3); fl=np.sign(st.diff().fillna(0)).values
    dU=(htf(df,d1,(d1.close>ema(d1.close,50)).astype(float))>0.5).values
    dD=(htf(df,d1,(d1.close<ema(d1.close,50)).astype(float))>0.5).values
    s4=htf(df,h4,supertrend(h4,10,3)).values if tf=='h1' else htf(df,d1,supertrend(d1,10,3)).values  # khung trên 1 bậc
    sD=htf(df,d1,supertrend(d1,10,3)).values
    vr=(df.volume/df.volume.rolling(20).mean()).values
    hh=df.high.rolling(50).max().shift(1).values; ll=df.low.rolling(50).min().shift(1).values
    near=np.where(fl==1,(hh-c)<2*A,np.where(fl==-1,(c-ll)<2*A,False))
    star2=(vr>1)&near
    trendOK=((fl==1)&dU)|((fl==-1)&dD)
    ctr=((fl==1)&dD)|((fl==-1)&dU)   # ngược xu hướng ngày
    up4=(s4==fl)                      # khung trên 1 bậc cùng chiều mới
    upD=(sD==fl)                      # Supertrend ngày cùng chiều mới
    V={'A gốc (chỉ theo ngày)':trendOK,
       'B không lọc':fl!=0,
       'C +ngược khi khung trên cùng chiều':trendOK|(ctr&up4),
       'D +ngược khi ★★':trendOK|(ctr&star2),
       'E +ngược khi khung trên cùng chiều & ★★':trendOK|(ctr&up4&star2),
       'F +ngược khi Supertrend ngày cùng chiều':trendOK|(ctr&upD),
       'G +ngược khi khung trên & khối lượng>TB':trendOK|(ctr&up4&(vr>1)),
    }
    print('=====',a,tf, '(khung trên =', '4 giờ' if tf=='h1' else 'ngày',')')
    for k,m in V.items():
        sig=np.where(m,fl,0)
        print(sp(bt(df,a,sig,stop_atr=3,exit_sig=fl),k))
    # riêng phần lệnh ngược
    for k,m in [('  chỉ lệnh ngược C',ctr&up4),('  chỉ lệnh ngược E',ctr&up4&star2),('  chỉ lệnh ngược F',ctr&upD)]:
        print(sp(bt(df,a,np.where(m,fl,0),stop_atr=3,exit_sig=fl),k))
