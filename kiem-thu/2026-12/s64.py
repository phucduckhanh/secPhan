# s64: so secPhan v3.2 (Supertrend 45') với chế độ "phá vỡ" của bitPhan 0.1.0, cộng R sau phí, theo giai đoạn
# 2020–23 / 2024–25 / 2026, và stress phí x2. Không có chặn DD 10% (bitPhan có chặn, làm ngừng vào lệnh giữa năm).
import numpy as np, pandas as pd
exec(open('s63.py').read().split('for a,F,sl,ref in')[0])
P=[('2020–23',1577836800,1704067200),('2024–25',1704067200,1767225600),('2026',1767225600,1794528000)]
def per(t):
    return [t[(t.t>=s)&(t.t<e)].R.sum() for _,s,e in P]
def st_trades(a,F,sl,ref,feek=1):
    m,b,sig,fl,A=sigs(a,F,sl,ref)
    u=((m.index.tz_convert(None)-pd.Timestamp('1970-01-01'))//pd.Timedelta(seconds=1)).values
    o,h,l=m.open.values,m.high.values,m.low.values
    bt=b.index.values; pos=np.searchsorted(u,bt+45*60); flips=np.where(fl!=0)[0]; out=[]; busy=-1
    for i in np.where(sig!=0)[0]:
        if bt[i]<1577836800 or bt[i]>=1794528000: continue
        d=sig[i]; j0=pos[i]
        if j0>=len(o) or j0<=busy or not np.isfinite(A[i]): continue
        slp=b.close.values[i]-d*sl*A[i]; nf=[x for x in flips[flips>i] if fl[x]==-d]; jx=pos[nf[0]] if nf else len(o)-1
        e=o[j0]; R=(e-slp)*d
        if R<=0.3*sl*A[i]: continue
        px=None
        for j in range(j0,jx):
            if (d==1 and l[j]<=slp) or (d==-1 and h[j]>=slp):
                px=o[j] if ((d==1 and o[j]<slp) or (d==-1 and o[j]>slp)) else slp; break
        if px is None: px=o[jx]; j=jx
        out.append((bt[i],(px-e)*d/R-feek*FEE[a]/100*e/R)); busy=j
    return pd.DataFrame(out,columns=['t','R'])
def ema(x,n): return pd.Series(x).ewm(span=n,adjust=False).mean().values
def adx(h,l,c,n=14):
    up=np.r_[0,np.diff(h)]; dn=np.r_[0,-np.diff(l)]
    pdm=np.where((up>dn)&(up>0),up,0); ndm=np.where((dn>up)&(dn>0),dn,0)
    tr=np.maximum(h-l,np.maximum(abs(h-np.r_[c[0],c[:-1]]),abs(l-np.r_[c[0],c[:-1]])))
    r=lambda x: pd.Series(x).ewm(alpha=1/n,adjust=False).mean().values
    at=r(tr); pdi=100*r(pdm)/at; ndi=100*r(ndm)/at; dx=100*abs(pdi-ndi)/np.maximum(pdi+ndi,1e-9)
    return r(dx)
def bo_trades(a,ref,feek=1):
    m=m15(a); m=m[m.index>='2019-10-01']; b=build(m,45)
    o,h,l,c=[b[k].values for k in ('open','high','low','close')]
    A=atr_rma(h,l,c,14); e21,e55=ema(c,21),ema(c,55); X=adx(h,l,c)
    up=(c>e21)&(e21>e55)&(e55>np.r_[[np.nan]*5,e55[:-5]]); dn=(c<e21)&(e21<e55)&(e55<np.r_[[np.nan]*5,e55[:-5]])
    rb=build(m,ref); r50=ema(rb.close.values,50)
    rup=pd.Series((rb.close.values>r50)&(r50>np.r_[[np.nan]*3,r50[:-3]]),rb.index).shift(1)
    rdn=pd.Series((rb.close.values<r50)&(r50<np.r_[[np.nan]*3,r50[:-3]]),rb.index).shift(1)
    keys=b.index.values-b.index.values%(ref*60); rup=rup.reindex(keys).fillna(False).values.astype(bool); rdn=rdn.reindex(keys).fillna(False).values.astype(bool)
    hi=pd.Series(h).shift(1).rolling(20).max().values; lo=pd.Series(l).shift(1).rolling(20).min().values
    rng=np.maximum(h-l,1e-9); body=abs(c-o)/rng
    lu=(c>hi+0.1*A)&~(np.r_[np.nan,c[:-1]]>np.r_[np.nan,(hi+0.1*A)[:-1]])&(c>o)&(body>=0.35)&((c-l)/rng>=0.65)&up&rup&(X>=18)
    ld=(c<lo-0.1*A)&~(np.r_[np.nan,c[:-1]]<np.r_[np.nan,(lo-0.1*A)[:-1]])&(c<o)&(body>=0.35)&((h-c)/rng>=0.65)&dn&rdn&(X>=18)
    bt=b.index.values; out=[]; i=60; n=len(c)
    while i<n-1:
        d=1 if lu[i] else (-1 if ld[i] else 0)
        if d==0 or bt[i]<1577836800 or bt[i]>=1794528000: i+=1; continue
        ref_s=(l[i-7:i+1].min()-0.2*A[i]) if d==1 else (h[i-7:i+1].max()+0.2*A[i])
        dist=abs(c[i]-ref_s)
        if dist>4.5*A[i]: i+=1; continue
        dist=max(dist,1.25*A[i]); s=c[i]-d*dist
        e=o[i+1]; R=(e-s)*d
        if R<=0: i+=1; continue
        best=e; px=None; below=0; j=i+1
        while j<n:
            if (d==1 and l[j]<=s) or (d==-1 and h[j]>=s):
                px=o[j] if ((d==1 and o[j]<s) or (d==-1 and o[j]>s)) else s; break
            best=max(best,h[j]) if d==1 else min(best,l[j])
            below=below+1 if (c[j]-e55[j])*d<0 else 0
            if below>=2: px=c[j]; break
            if (best-e)*d>=1.5*R:
                ns=best-d*3*A[j]; ns=min(ns,c[j]) if d==1 else max(ns,c[j]); s=max(s,ns) if d==1 else min(s,ns)
            j+=1
        if px is None: px=c[n-1]; j=n-1
        out.append((bt[i],(px-e)*d/R-feek*FEE[a]/100*e/R)); i=j+2
    return pd.DataFrame(out,columns=['t','R'])
CFG={'btc':(2,2,240),'eth':(2,2,None),'xau':(3,3,180)}
for a,(F,sl,ref) in CFG.items():
    for k in (1,2):
        t=st_trades(a,F,sl,ref,k); r=per(t); cs=t.R.cumsum(); dd=(cs.cummax().clip(lower=0)-cs).max()
        print(f'{a}\tsecPhan v3.2\tphí x{k}\t{len(t)} lệnh\t'+'\t'.join(f'{x:+.0f}' for x in r)+f'\ttổng {t.R.sum():+.0f}R\tsụt {dd:.0f}R',flush=True)
        t=bo_trades(a,ref or 240,k); r=per(t); cs=t.R.cumsum(); dd=(cs.cummax().clip(lower=0)-cs).max()
        print(f'{a}\tbitPhan phá vỡ\tphí x{k}\t{len(t)} lệnh\t'+'\t'.join(f'{x:+.0f}' for x in r)+f'\ttổng {t.R.sum():+.0f}R\tsụt {dd:.0f}R',flush=True)
