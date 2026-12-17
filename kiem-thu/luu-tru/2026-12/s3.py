import sys,numpy as np,pandas as pd
from lib2 import *
from s1 import supertrend
def J(asset,tf,n=10,m=3,de=50,stop=3,start=None):
    df=load(asset,tf); d1=load(asset,'d1')
    if asset=='btc': df=df[df.index>='2018-06-01']
    st_=supertrend(df,n,m); fl=np.sign(st_.diff().fillna(0)).values
    if de:
        dU=htf(df,d1,(d1.close>ema(d1.close,de)).astype(float))>0.5
        dD=htf(df,d1,(d1.close<ema(d1.close,de)).astype(float))>0.5
        s=np.where((fl==1)&dU,1,np.where((fl==-1)&dD,-1,0))
    else: s=fl
    return bt(df,asset,s,stop_atr=stop,exit_sig=fl), df
if __name__=='__main__':
    for asset in ['xau','btc']:
        for tf in ['m15','h1','h4']:
            print(f'===== {asset} {tf}',flush=True)
            for m in [2,2.5,3,4]:
                for de in [0,20,50,100]:
                    t,_=J(asset,tf,10,m,de)
                    print(sp(t,f'm{m} D1ema{de}'),flush=True)
