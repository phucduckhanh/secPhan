import sys,numpy as np,pandas as pd
from lib2 import *
from s1 import supertrend
def run(asset,tf):
    df=load(asset,tf); d1=load(asset,'d1')
    if asset=='btc': df=df[df.index>='2018-06-01']
    c=df.close; e5=ema(c,5); e20=ema(c,20); e50=ema(c,50); e200=ema(c,200); r2=rsi(c,2); a=atr(df)
    dU=htf(df,d1,(d1.close>ema(d1.close,50)).astype(float))>0.5
    dD=htf(df,d1,(d1.close<ema(d1.close,50)).astype(float))>0.5
    R=[]
    lH=dU&(c>e200)&(r2<10); sH=dD&(c<e200)&(r2>90); sh=np.where(lH,1,np.where(sH,-1,0))
    for sa,ta in [(3,3),(3,4),(4,4)]:
        R.append((f'H dip-in-trend st{sa} trail{ta}',bt(df,asset,sh,stop_atr=sa,trail_atr=ta)))
    for m in [1.5,2,2.5]:
        up=e20+m*a; dn=e20-m*a
        g=np.where((c>up)&(c.shift(1)<=up.shift(1)),1,np.where((c<dn)&(c.shift(1)>=dn.shift(1)),-1,0))
        gf=np.where((g==1)&dU,1,np.where((g==-1)&dD,-1,0))
        for ta in [3,4]:
            R.append((f'I kelt{m} trail{ta}',bt(df,asset,g,stop_atr=2,trail_atr=ta)))
            R.append((f'I kelt{m} trail{ta} +D1',bt(df,asset,gf,stop_atr=2,trail_atr=ta)))
    st_=supertrend(df); fl=np.sign(st_.diff().fillna(0)).values
    R.append(('J supertrend SAR',bt(df,asset,fl,rev=True,unit_atr=3)))
    flf=np.where((fl==1)&dU,1,np.where((fl==-1)&dD,-1,0))
    xS=np.where(fl==1,1,np.where(fl==-1,-1,0))
    R.append(('J supertrend +D1 exit flip',bt(df,asset,flf,unit_atr=3,exit_sig=xS)))
    R.append(('J supertrend +D1 exit flip st3',bt(df,asset,flf,stop_atr=3,exit_sig=xS)))
    # K: supertrend direction, enter on pullback limit 1 ATR from close, wait 10 bars
    for lo in [0.5,1.0]:
        R.append((f'K st flip limit{lo} trail3',bt(df,asset,fl,stop_atr=3,trail_atr=3,limit_off=lo,limit_wait=10)))
    print(f'===== {asset} {tf}')
    for k,t in R: print(sp(t,k))
for asset in sys.argv[1].split(','):
    for tf in sys.argv[2].split(','): run(asset,tf)
