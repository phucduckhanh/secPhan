import numpy as np, pandas as pd
from lib import ema,rma,atr,rsi,dmi
D='/home/user/btdata/'
REVX=[False]
COST={'xau':lambda c: 0.30, 'btc':lambda c: c*0.0006}   # round-trip cost in price: gold 0.3$/oz, BTC 0.06% (spread+commission)
def load(a,tf): return pd.read_pickle(D+('btc/' if a=='btc' else '')+tf+'.pkl')
def htf(df,h,s):
    """series s computed on htf h, value of last CLOSED htf bar, aligned to df (no lookahead)"""
    s=s.shift(1); s.index=s.index  # known from start of next htf bar
    return s.reindex(df.index,method='ffill')

def bt(df,asset,sig,stop_atr=None,tgt_r=None,trail_atr=None,maxbars=None,exit_sig=None,unit_atr=None,be_r=None,rev=False,limit_off=None,limit_wait=3,part=None,costx=1.0):
    """sig[i]=+1/-1 decided at close of bar i -> entry at open of bar i+1 (or limit order at close-off*ATR valid limit_wait bars)
    stop_atr: initial stop distance in ATR (None=no stop); unit_atr: R unit when no stop
    exit_sig[i]: +1 closes shorts,-1 closes longs (at next open); rev: opposite signal reverses
    returns trades with R, MAE (R), MFE (R), after-stop reversal flag"""
    o=df.open.values;h=df.high.values;l=df.low.values;c=df.close.values
    A=atr(df).values; n=len(c); sig=np.asarray(sig); ex=None if exit_sig is None else np.asarray(exit_sig)
    cf=COST[asset]; out=[]; i=0
    while i<n-2:
        d=sig[i]
        if d==0 or not np.isfinite(A[i]): i+=1; continue
        a=A[i]
        if limit_off is not None:
            lp=c[i]-d*limit_off*a; k=i+1; filled=False
            while k<n and k<=i+limit_wait:
                if (d==1 and l[k]<=lp) or (d==-1 and h[k]>=lp): filled=True; break
                k+=1
            if not filled: i+=1; continue
            e=min(o[k],lp) if d==1 else max(o[k],lp); j0=k
        else:
            e=o[i+1]; j0=i+1
        R=(stop_atr if stop_atr else unit_atr)*a
        sl=e-d*stop_atr*a if stop_atr else None
        best=e; mae=0.0; mfe=0.0; px=None; j=j0; why=''; pr=0.0; pf_=0.0
        while j<n:
            # stop first (conservative)
            if sl is not None and ((d==1 and l[j]<=sl) or (d==-1 and h[j]>=sl)):
                px=sl
                if (d==1 and o[j]<sl) or (d==-1 and o[j]>sl): px=o[j]
                why='sl'; break
            mae=max(mae,(e-l[j])*d/R if d==1 else (h[j]-e)/R)
            mfe=max(mfe,(h[j]-e)/R if d==1 else (e-l[j])/R)
            if tgt_r is not None:
                t=e+d*tgt_r*R
                if (d==1 and h[j]>=t) or (d==-1 and l[j]<=t):
                    px=max(t,o[j]) if d==1 else min(t,o[j]); why='tp'; break
            if part is not None and pf_==0 and mfe>=part[0]:
                pr=part[1]*part[0]; pf_=part[1]
                if sl is not None: sl=max(sl,e) if d==1 else min(sl,e)
            if be_r is not None and sl is not None and mfe>=be_r:
                sl=max(sl,e) if d==1 else min(sl,e)
            if trail_atr is not None:
                best=max(best,h[j]) if d==1 else min(best,l[j])
                ns=best-d*trail_atr*A[j]
                sl=ns if sl is None else (max(sl,ns) if d==1 else min(sl,ns))
            if j+1<n:
                if ex is not None and ex[j]==-d: px=o[j+1]; why='x'; j=j+1; break
                if rev and sig[j]==-d: px=o[j+1]; why='rev'; j=j+1; break
                if maxbars and j-j0+1>=maxbars: px=o[j+1]; why='time'; j=j+1; break
            j+=1
        if px is None: break
        r=pr+(1-pf_)*(px-e)*d/R - costx*cf(e)/R
        # reversal after stop: within 20 bars after stop, price reaches entry+1R in trade direction
        revf=False
        if r<0:
            seg=slice(j,min(n,j+20))
            revf=bool((h[seg].max()>=e+R) if d==1 else (l[seg].min()<=e-R))
        out.append((df.index[i],d,r,mae,mfe,j-j0,why,revf,R/e))
        i = j-1 if ((rev and why=='rev') or (why=='x' and REVX[0])) else j
    return pd.DataFrame(out,columns=['t','d','R','mae','mfe','bars','why','rev','riskpct'])

def st(t,label=''):
    if len(t)<5: return f'{label:34s} n={len(t)}'
    R=t.R; eq=R.cumsum(); dd=(eq.cummax()-eq).max()
    pf=R[R>0].sum()/max(1e-9,-R[R<0].sum())
    yrs=max(0.5,(t.t.iloc[-1]-t.t.iloc[0]).days/365.25)
    ls=(R<0); rv=t.rev[ls].mean() if ls.any() else 0
    return f'{label:34s} n={len(t):5d} /n={len(t)/yrs:4.0f} W={100*(R>0).mean():3.0f}% E={R.mean():+.3f} PF={pf:4.2f} Σ={R.sum():+7.1f} DD={dd:5.1f} lỗ→đảo={100*rv:3.0f}%'
def sp(t,label,cut='2024-01-01'):
    return st(t[t.t<cut],label+' IS')+'\n'+st(t[t.t>=cut],label+' OOS')
def py(t): return t.groupby(t.t.dt.year).R.sum().round(1).to_dict()
