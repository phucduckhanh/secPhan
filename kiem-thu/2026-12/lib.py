import numpy as np, pandas as pd
D='/home/user/btdata/'
def load(tf): return pd.read_pickle(D+tf+'.pkl')
def ema(s,n): return s.ewm(span=n,adjust=False).mean()
def rma(s,n): return s.ewm(alpha=1/n,adjust=False).mean()
def atr(df,n=14):
    pc=df.close.shift(1); tr=pd.concat([df.high-df.low,(df.high-pc).abs(),(df.low-pc).abs()],axis=1).max(axis=1)
    return rma(tr,n)
def rsi(c,n=14):
    d=c.diff(); up=rma(d.clip(lower=0),n); dn=rma((-d).clip(lower=0),n)
    return 100-100/(1+up/dn)
def dmi(df,n=14):
    up=df.high.diff(); dn=-df.low.diff()
    pdm=np.where((up>dn)&(up>0),up,0.0); mdm=np.where((dn>up)&(dn>0),dn,0.0)
    a=atr(df,n); pdi=100*rma(pd.Series(pdm,df.index),n)/a; mdi=100*rma(pd.Series(mdm,df.index),n)/a
    dx=100*(pdi-mdi).abs()/(pdi+mdi); return pdi,mdi,rma(dx,n)
def htf_map(df,h,col):
    """value of h[col] at the last CLOSED htf bar, aligned to df index"""
    s=h[col].shift(1)  # value known at start of next htf bar
    return s.reindex(df.index,method='ffill')

def run(df,sig,sld,mode='secphan',cost=0.3,tps=(1,1.5,2,3),trail=True,maxbars=None,trailatr=None,entry_px=None,tgt=2.0):
    """sig: +1/-1/0 at bar close; sld: SL distance (price). entry at close (or entry_px).
    modes: secphan (4 TP scaling + trail), fixed (single target tgt R), trail (ATR chandelier, trailatr*ATR)"""
    o=df.open.values;h=df.high.values;l=df.low.values;c=df.close.values
    A=atr(df).values
    n=len(c); trades=[]; i=0
    sig=np.asarray(sig); sld=np.asarray(sld)
    while i<n-1:
        d=sig[i]
        if d==0 or not np.isfinite(sld[i]) or sld[i]<=0: i+=1; continue
        e=c[i] if entry_px is None else entry_px[i]
        r=sld[i]; sl=e-d*r; stage=0; real=0.0; j=i+1; ex=None
        best=e
        while j<n:
            if (d==1 and l[j]<=sl) or (d==-1 and h[j]>=sl):
                px=sl
                if (d==1 and o[j]<sl) or (d==-1 and o[j]>sl): px=o[j]   # gap
                if mode=='secphan': real+=(4-stage)/4*((px-e)*d/r)
                else: real+=(px-e)*d/r
                ex=j;break
            if mode=='secphan':
                while stage<4:
                    t=e+d*tps[stage]*r
                    if (d==1 and h[j]>=t) or (d==-1 and l[j]<=t):
                        real+=tps[stage]/4; stage+=1
                        if trail and stage==1: sl=e
                        if trail and stage==2: sl=e+d*tps[0]*r
                    else: break
                if stage==4: ex=j;break
            elif mode=='fixed':
                t=e+d*tgt*r
                if (d==1 and h[j]>=t) or (d==-1 and l[j]<=t): real+=tgt; ex=j;break
            elif mode=='trail':
                best=max(best,h[j]) if d==1 else min(best,l[j])
                ns=best-d*trailatr*A[j]
                sl=max(sl,ns) if d==1 else min(sl,ns)
            if maxbars and j-i>=maxbars:
                if mode=='secphan': real+=(4-stage)/4*((c[j]-e)*d/r)
                else: real+=(c[j]-e)*d/r
                ex=j;break
            j+=1
        if ex is None: break
        real-=cost/r
        trades.append((df.index[i],d,real,r,ex-i))
        i=ex  # next signal allowed after exit bar (signal on exit bar allowed in pine? use ex)
    return pd.DataFrame(trades,columns=['t','d','R','risk','bars'])

def stats(t,label=''):
    if len(t)==0: return f'{label:28s} n=0'
    R=t.R; eq=R.cumsum(); dd=(eq.cummax()-eq).max()
    pf=R[R>0].sum()/max(1e-9,-R[R<0].sum())
    yrs=(t.t.iloc[-1]-t.t.iloc[0]).days/365.25 or 1
    return f'{label:28s} n={len(t):5d} /năm={len(t)/yrs:5.0f} thắng={100*(R>0).mean():4.0f}% TB={R.mean():+.3f}R PF={pf:4.2f} tổng={R.sum():+7.1f}R DD={dd:5.1f}R'
def split(t,label):
    a=t[t.t<'2024-01-01']; b=t[t.t>='2024-01-01']
    return stats(a,label+' IS20-23')+'\n'+stats(b,label+' OOS24-26')
def peryear(t):
    return t.groupby(t.t.dt.year).R.agg(['count','sum','mean']).round(2).T.to_string()
