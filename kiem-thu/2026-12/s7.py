import lib2; lib2.REVX[0]=True
from lib2 import *
import numpy as np, pandas as pd
from s1 import supertrend
def stdir(df,m=3): 
    st=supertrend(df,10,m); return st
CX=2
for a in ['xau','btc']:
    m15=load(a,'m15'); h1=load(a,'h1'); h4=load(a,'h4'); d1=load(a,'d1')
    if a=='btc': m15=m15[m15.index>='2018-06-01']
    dU=htf(m15,d1,(d1.close>ema(d1.close,50)).astype(float))
    t1=htf(m15,h1,stdir(h1)); t4=htf(m15,h4,stdir(h4))
    f15=np.sign(stdir(m15).diff().fillna(0)).values
    st15=stdir(m15).values
    D=np.where(dU>0.5,1,-1)
    # exit series on m15: H1 supertrend flips (mapped)
    x1=np.sign(pd.Series(t1.values).diff().fillna(0)).values
    print('=====',a)
    cases={}
    # A: M15 flip in D direction (baseline)
    cases['A 15p lật + ngày']=(np.where((f15!=0)&(f15==D),f15,0),dict(exit_sig=f15))
    # B: + H1 supertrend same dir
    cases['B 15p lật + ngày + H1']=(np.where((f15!=0)&(f15==D)&(t1.values==f15),f15,0),dict(exit_sig=f15))
    # C: + H1 + H4
    cases['C 15p lật + ngày + H1 + H4']=(np.where((f15!=0)&(f15==D)&(t1.values==f15)&(t4.values==f15),f15,0),dict(exit_sig=f15))
    # D: entry M15 flip aligned D+H1, exit when H1 flips (hold longer)
    cases['D vào 15p (ngày+H1), thoát khi H1 lật']=(np.where((f15!=0)&(f15==D)&(t1.values==f15),f15,0),dict(exit_sig=x1))
    cases['E vào 15p (ngày+H1+H4), thoát khi H1 lật']=(np.where((f15!=0)&(f15==D)&(t1.values==f15)&(t4.values==f15),f15,0),dict(exit_sig=x1))
    for k,(s,kw) in cases.items():
        print(sp(bt(m15,a,s,stop_atr=3,costx=CX,**kw),k)) if k[0] in 'C' else None
