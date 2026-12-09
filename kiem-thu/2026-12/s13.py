# s13: quản lý lệnh trên bộ tham số đề xuất
import lib2; lib2.REVX[0]=True
from lib2 import *
import numpy as np, pandas as pd
from s1 import supertrend
C=[('xau','h1',10,3,50,3,'vàng 1 giờ HIỆN TẠI'),('xau','h1',10,3,100,3,'vàng 1 giờ EMA100'),('xau','h4',10,3,100,3,'vàng 4 giờ EMA100'),
   ('btc','h1',10,3,50,3,'BTC 1 giờ HIỆN TẠI'),('btc','h1',10,2,50,3,'BTC 1 giờ hệ số 2'),('btc','h4',10,3,50,3,'BTC 4 giờ HIỆN TẠI'),('btc','h4',10,2.5,0,2,'BTC 4 giờ không lọc SL2')]
for a,tf,L,F,n,sl,lab in C:
    df=load(a,tf); d1=load(a,'d1')
    if a=='btc': df=df[df.index>='2018-06-01']
    fl=np.sign(supertrend(df,L,F).diff().fillna(0)).values
    f=htf(df,d1,np.sign(d1.close-ema(d1.close,n))).values if n else fl
    sig=np.where(f==fl,fl,0)
    print('=====',lab)
    for vl,kw in [('giữ tới khi Supertrend lật',{}),('dời SL hoà vốn ở 1R',dict(be_r=1)),('chốt 1/2 ở 1R',dict(part=(1,0.5))),('chốt 1/2 ở 2R',dict(part=(2,0.5))),
                  ('SL kéo 3 ATR',dict(trail_atr=3)),('SL kéo 4 ATR',dict(trail_atr=4)),('TP cố định 3R',dict(tgt_r=3)),('TP cố định 5R',dict(tgt_r=5))]:
        t=bt(df,a,sig,stop_atr=sl,exit_sig=fl,**kw)
        print(sp(t,vl))
    t=bt(df,a,sig,stop_atr=sl,exit_sig=fl); print('  theo năm:',py(t))
