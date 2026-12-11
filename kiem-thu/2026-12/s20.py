# s20: chế độ lướt — khung quyết định 15 phút và 45 phút, vàng + BTC, dò hệ số / bộ lọc / SL (có phí)
import lib2; lib2.REVX[0]=True
from lib2 import *
from s1 import supertrend
import itertools, pandas as pd, numpy as np, multiprocessing as mp
def r45(df): return df.resample('45min',origin='start_day').agg({'open':'first','high':'max','low':'min','close':'last','volume':'sum'}).dropna()
def job(args):
    a,tf=args
    m=load(a,'m15'); 
    if a=='btc': m=m[m.index>='2018-06-01']
    df = m if tf=='15' else r45(m)
    h1=load(a,'h1'); h4=load(a,'h4'); d1=load(a,'d1')
    F_={}
    F_['none']=None
    F_['1h']=htf(df,h1,supertrend(h1,10,3)).values
    F_['4h']=htf(df,h4,supertrend(h4,10,3)).values
    en=100 if a=='xau' else 50
    F_['D']=htf(df,d1,np.sign(d1.close-ema(d1.close,en))).values
    F_['1h+4h']=np.where(F_['1h']==F_['4h'],F_['1h'],0)
    F_['1h+D']=np.where(F_['1h']==F_['D'],F_['1h'],0)
    F_['4h+D']=np.where(F_['4h']==F_['D'],F_['4h'],0)
    rows=[]
    for Fc in [2,2.5,3,4]:
        fl=np.sign(supertrend(df,10,Fc).diff().fillna(0)).values
        for fn,fv in F_.items():
            sig=fl if fv is None else np.where(fv==fl,fl,0)
            for sl in [2,3]:
                t=bt(df,a,sig,stop_atr=sl,exit_sig=fl)
                for per,msk in [('IS',t.t<'2024-01-01'),('OOS',t.t>='2024-01-01')]:
                    x=t[msk]; 
                    if len(x)<10: continue
                    R=x.R; eq=R.cumsum(); yrs=max(.5,(x.t.iloc[-1]-x.t.iloc[0]).days/365.25)
                    rows.append(dict(a=a,tf=tf,F=Fc,filt=fn,sl=sl,per=per,npy=len(x)/yrs,E=R.mean(),Spy=R.sum()/yrs,DD=(eq.cummax()-eq).max(),W=(R>0).mean()))
        print(a,tf,Fc,flush=True)
    return rows
if __name__=='__main__':
    with mp.Pool(4) as p: out=p.map(job,[('xau','15'),('xau','45'),('btc','15'),('btc','45')])
    pd.DataFrame([r for o in out for r in o]).to_pickle('s20.pkl')
