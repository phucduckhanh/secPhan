import sys,numpy as np,pandas as pd
from lib2 import *
def supertrend(df,n=10,m=3):
    a=atr(df,n).values; hl=((df.high+df.low)/2).values; c=df.close.values
    up=hl-m*a; dn=hl+m*a; N=len(c); fu=up.copy(); fd=dn.copy(); tr=np.ones(N)
    for i in range(1,N):
        fu[i]=max(up[i],fu[i-1]) if c[i-1]>fu[i-1] else up[i]
        fd[i]=min(dn[i],fd[i-1]) if c[i-1]<fd[i-1] else dn[i]
        tr[i]= 1 if c[i]>fd[i-1] else (-1 if c[i]<fu[i-1] else tr[i-1])
    return pd.Series(tr,df.index)
def strategies(df,d1):
    c=df.close; e5=ema(c,5); e20=ema(c,20); e50=ema(c,50); e200=ema(c,200); r2=rsi(c,2); a=atr(df)
    up=(c>e200)&(e50>e200); dn=(c<e200)&(e50<e200)
    dU=htf(df,d1,(d1.close>ema(d1.close,50)).astype(float))>0.5
    dD=htf(df,d1,(d1.close<ema(d1.close,50)).astype(float))>0.5
    S={}
    st_=supertrend(df); fl=st_.diff().fillna(0)
    S['A supertrend SAR']=(np.sign(fl).values,dict(rev=True,unit_atr=3))
    S['A2 supertrend+trail3']=(np.sign(fl).values,dict(stop_atr=3,trail_atr=3))
    dh=df.high.rolling(20).max().shift(1); dl=df.low.rolling(20).min().shift(1)
    sB=np.where(c>dh,1,np.where(c<dl,-1,0))
    S['B donchian20 trail3']=(sB,dict(stop_atr=2,trail_atr=3))
    lc=(up&(r2<10)); sc=(dn&(r2>90)); sC=np.where(lc,1,np.where(sc,-1,0))
    xC=np.where(c>e5,-1,np.where(c<e5,1,0))
    S['C pullback RSI2 exitEMA5 st3']=(sC,dict(stop_atr=3,exit_sig=xC,maxbars=10))
    lD=(dU&(c>e50)&(r2<10)); sD_=(dD&(c<e50)&(r2>90)); sD=np.where(lD,1,np.where(sD_,-1,0))
    S['D pullback D1trend st3']=(sD,dict(stop_atr=3,exit_sig=xC,maxbars=10))
    S['D2 pullback D1trend tgt1.5 st2']=(sD,dict(stop_atr=2,tgt_r=1.0,maxbars=20))
    bb=c.rolling(20).std(); lo=e20-2*bb; hi=e20+2*bb
    sE=np.where(c<lo,1,np.where(c>hi,-1,0)); xE=np.where(c>e20,-1,np.where(c<e20,1,0))
    S['E bollinger MR st3']=(sE,dict(stop_atr=3,exit_sig=xE,maxbars=20))
    x=np.sign((e20>e50).astype(int).diff().fillna(0)).values
    S['F ema20/50 cross trail3']=(x,dict(stop_atr=3,trail_atr=3))
    sG=np.where((c>e20+2*a)&(c.shift(1)<=e20.shift(1)+2*a.shift(1)),1,np.where((c<e20-2*a)&(c.shift(1)>=e20.shift(1)-2*a.shift(1)),-1,0))
    S['G keltner brk trail3']=(sG,dict(stop_atr=2,trail_atr=3))
    return S
if __name__=='__main__':
    for asset in sys.argv[1].split(','):
        d1=load(asset,'d1')
        for tf in sys.argv[2].split(','):
            df=load(asset,tf)
            if asset=='btc': df=df[df.index>='2018-06-01']
            print(f'===== {asset} {tf}',flush=True)
            for k,(s,kw) in strategies(df,d1).items():
                t=bt(df,asset,s,**kw); print(sp(t,k),flush=True)
