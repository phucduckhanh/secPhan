# s14: cổ phiếu Mỹ, nến ngày (17 mã lớn), dò tham số theo kiểu Tuần -> Ngày
import lib2; lib2.REVX[0]=True
from lib2 import *
import numpy as np, pandas as pd, glob, itertools
from s1 import supertrend
lib2.COST['stk']=lambda c: c*0.001
S={}
for f in glob.glob('/home/user/usst/n*/*/*.csv'):
    x=pd.read_csv(f,parse_dates=['Date']).set_index('Date')[['Open','High','Low','Close','Volume']]
    x.columns=['open','high','low','close','volume']; x=x[x.index>='2010-01-01'].dropna()
    S[f.split('/')[-2]]=x
rows=[]
for sym,df in S.items():
    w=df.resample('W-FRI').agg({'open':'first','high':'max','low':'min','close':'last','volume':'sum'}).dropna()
    filt={'none':None}
    for n in [10,20,50]: filt[f'W{n}']=htf(df,w,np.sign(w.close-ema(w.close,n))).values
    filt['WST']=htf(df,w,supertrend(w,10,3)).values
    for n in [50,100,200]: filt[f'D{n}']=np.sign(df.close-ema(df.close,n)).shift(1).values
    for L,F in itertools.product([7,10,14,20],[2,2.5,3,3.5,4]):
        fl=np.sign(supertrend(df,L,F).diff().fillna(0)).values
        for fn,fv in filt.items():
            base=fl if fv is None else np.where(fv==fl,fl,0)
            for side in ['buy','both']:
                sig=np.where(base==1,1,0) if side=='buy' else base
                for sl in [2,3,4,6]:
                    t=bt(df,'stk',sig,stop_atr=sl,exit_sig=fl)
                    for per,m in [('IS',t.t<'2020-01-01'),('OOS',t.t>='2020-01-01')]:
                        x=t[m]
                        if len(x)==0: continue
                        yrs=10 if per=='IS' else 6.9
                        R=x.R; eq=R.cumsum(); dd=(eq.cummax()-eq).max()
                        rows.append(dict(sym=sym,L=L,F=F,filt=fn,side=side,sl=sl,per=per,n=len(x),E=R.mean(),Spy=R.sum()/yrs,DD=dd))
    print(sym,flush=True)
pd.DataFrame(rows).to_pickle('s14.pkl')
