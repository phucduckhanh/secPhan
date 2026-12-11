# s24: khung lướt bao nhiêu phút là hợp lý? Khung quyết định D x khung quy chiếu R (gấp 2-6 lần), vàng + BTC, có phí
import lib2; lib2.REVX[0]=True
from lib2 import *
from s1 import supertrend
import pandas as pd, numpy as np, multiprocessing as mp
def rs(m,mins):
    if mins==15: return m
    return m.resample(f'{mins}min',origin='start_day').agg({'open':'first','high':'max','low':'min','close':'last','volume':'sum'}).dropna()
DS=[15,30,45,60,90,120,180,240]
def job(args):
    a,D=args
    m=load(a,'m15')
    if a=='btc': m=m[m.index>='2018-06-01']
    df=rs(m,D); rows=[]
    for k in [2,3,4,6]:
        Rm=D*k
        if Rm>1440: continue
        hr=rs(m,Rm); fR=htf(df,hr,supertrend(hr,10,3)).values
        for F in [2,2.5,3,4]:
            fl=np.sign(supertrend(df,10,F).diff().fillna(0)).values
            sig=np.where(fR==fl,fl,0)
            for sl in [2,3]:
                t=bt(df,a,sig,stop_atr=sl,exit_sig=fl)
                for per,msk in [('IS',t.t<'2024-01-01'),('OOS',t.t>='2024-01-01')]:
                    x=t[msk]
                    if len(x)<10: continue
                    R=x.R;eq=R.cumsum();y=max(.5,(x.t.iloc[-1]-x.t.iloc[0]).days/365.25)
                    rows.append(dict(a=a,D=D,Rm=Rm,F=F,sl=sl,per=per,npy=len(x)/y,E=R.mean(),Spy=R.sum()/y,DD=(eq.cummax()-eq).max()))
    print(a,D,flush=True); return rows
if __name__=='__main__':
    jobs=[(a,D) for D in DS for a in ['btc','xau']]
    with mp.Pool(4) as p: out=p.map(job,jobs)
    pd.DataFrame([r for o in out for r in o]).to_pickle('s24.pkl')
