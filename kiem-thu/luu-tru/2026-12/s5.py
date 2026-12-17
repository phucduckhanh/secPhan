import numpy as np,pandas as pd
from lib import run, atr
from lib2 import load, COST
from strat import secphan
for asset in ['xau','btc']:
  for tf,hf in [('m15','h1'),('h1','h4')]:
    df=load(asset,tf); h=load(asset,hf)
    if asset=='btc': df=df[df.index>='2018-06-01']
    sig,sld=secphan(df,h)
    cost=0.3 if asset=='xau' else float(df.close.median()*0.0006)
    t=run(df,sig,sld,mode='secphan',cost=cost)
    idx={k:i for i,k in enumerate(df.index)}
    H=df.high.values;L=df.low.values;C=df.close.values
    rv=[]
    for _,r in t.iterrows():
        if r.R>=0: continue
        i=idx[r.t]; j=i+int(r.bars); e=C[i]; seg=slice(j,min(len(C),j+20))
        rv.append(H[seg].max()>=e+r.risk if r.d==1 else L[seg].min()<=e-r.risk)
    yrs=(t.t.iloc[-1]-t.t.iloc[0]).days/365.25
    print(asset,tf,'n/năm=%.0f thắng=%.0f%% TB=%+.3fR lỗ→đảo=%.0f%%'%(len(t)/yrs,100*(t.R>0).mean(),t.R.mean(),100*np.mean(rv)))
