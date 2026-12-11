# s21: ứng viên lướt 15 phút / 45 phút, không lọc ngày; thử giới hạn phiên và đóng hết cuối phiên
import numpy as np, pandas as pd
from lib import atr
from lib2 import load, htf, COST
from s1 import supertrend
from s20 import r45
COST['xau']=lambda c:0.30; COST['btc']=lambda c:c*0.0006
def run(df,a,sig,fl,sl_atr,flat=None,fin=0.0):
    o=df.open.values;h=df.high.values;l=df.low.values;c=df.close.values;A=atr(df).values;n=len(c);idx=df.index
    out=[];i=0
    while i<n-2:
        d=sig[i]
        if d==0 or not np.isfinite(A[i]): i+=1; continue
        j0=i+1;e=o[j0];R=sl_atr*A[i];sl=e-d*R;j=j0;px=None
        while j<n:
            if (d==1 and l[j]<=sl) or (d==-1 and h[j]>=sl):
                px=sl if not ((d==1 and o[j]<sl) or (d==-1 and o[j]>sl)) else o[j]; why='sl'; break
            if j+1<n and (fl[j]==-d or (flat is not None and flat[j])): px=o[j+1]; why='x'; j+=1; break
            j+=1
        if px is None: break
        days=(idx[j]-idx[j0]).total_seconds()/86400
        r=(px-e)*d/R-COST[a](e)/R-fin*e*days/365/R
        out.append((idx[j0],r)); i=j if why=='sl' else j-1
    return pd.DataFrame(out,columns=['t','R'])
def rep(lab,t):
    s=[]
    for m in [t.t<'2024-01-01',t.t>='2024-01-01']:
        x=t[m];R=x.R;eq=R.cumsum();y=max(.5,(x.t.iloc[-1]-x.t.iloc[0]).days/365.25)
        s.append(f'n/năm={len(x)/y:4.0f} E={R.mean():+.2f} R/năm={R.sum()/y:+6.1f} DD={(eq.cummax()-eq).max():5.1f}')
    print(f'  {lab:40s} IS {s[0]} | OOS {s[1]}',flush=True)
C=[('xau','15',2.5,'1h+4h',3),('xau','15',4,'1h',2),('xau','45',2,'1h',3),('xau','45',2,'none',3),('xau','60',3,'D',3),
   ('btc','15',4,'1h+4h',2),('btc','45',2,'4h',2),('btc','45',2.5,'4h',2),('btc','60',2,'D',3),('btc','60',2,'4h',3)]
for a,tf,F,fn,sl in C:
    m=load(a,'m15'); 
    if a=='btc': m=m[m.index>='2018-06-01']
    df=m if tf=='15' else r45(m) if tf=='45' else load(a,'h1')
    if a=='btc': df=df[df.index>='2018-06-01']
    h1=load(a,'h1');h4=load(a,'h4');d1=load(a,'d1')
    from lib import ema
    fl=np.sign(supertrend(df,10,F).diff().fillna(0)).values
    f1=htf(df,h1,supertrend(h1,10,3)).values; f4=htf(df,h4,supertrend(h4,10,3)).values
    fD=htf(df,d1,np.sign(d1.close-ema(d1.close,100 if a=='xau' else 50))).values
    fv={'none':None,'1h':f1,'4h':f4,'1h+4h':np.where(f1==f4,f1,0),'D':fD}[fn]
    sig=fl if fv is None else np.where(fv==fl,fl,0)
    hr=df.index.hour.values if df.index.tz is None else df.index.tz_convert('UTC').hour.values
    ses=(hr>=7)&(hr<19); flat=(hr>=19)|(hr<7)
    print('=====',a,tf,'F',F,'lọc',fn,'SL',sl)
    fin=0.04 if a=='xau' else 0.18
    rep('cả ngày, giữ qua đêm (có phí qua đêm)',run(df,a,sig.astype(int),fl,sl,fin=fin))
    rep('chỉ vào 14h–02h VN, giữ qua đêm',run(df,a,np.where(ses,sig,0).astype(int),fl,sl,fin=fin))
    rep('chỉ vào 14h–02h VN, đóng hết 02h VN',run(df,a,np.where(ses,sig,0).astype(int),fl,sl,flat=flat))
