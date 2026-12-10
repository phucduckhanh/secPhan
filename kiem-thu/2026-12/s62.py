# s62: kiểm robot MT5 v3.2.0 — dịch nguyên logic mq5 (gộp M15 theo mốc UTC, Supertrend kiểu ta.supertrend, quy chiếu d[1])
# rồi so tín hiệu và kết quả với mô phỏng v3.2 của s59 (cùng dữ liệu, mốc 0)
from eng import *
from s1 import supertrend
import numpy as np, pandas as pd
def rs2(m,mins,off=0):
    return m.resample(f'{mins}min',origin='start_day',offset=f'{off}min').agg({'open':'first','high':'max','low':'min','close':'last','volume':'sum'}).dropna()
def m15(a):
    m=pd.read_pickle(f'/home/user/btdata/{a}/m15.pkl') if a not in ('xau','btc') else load(a,'m15')
    return m[m.index>=('2020-01-01' if a=='xau' else '2018-06-01')]
def build(m,P):  # như BuildBars: key = u - u % P (giây epoch UTC)
    ix=m.index.tz_convert(None) if m.index.tz is not None else m.index
    u=((ix-pd.Timestamp('1970-01-01'))//pd.Timedelta(seconds=1)).values.astype('int64')
    key=u-u%(P*60); g=m.groupby(key)
    b=pd.DataFrame({'open':g.open.first(),'high':g.high.max(),'low':g.low.min(),'close':g.close.last()})
    return b
def atr_rma(h,l,c,n):
    tr=np.maximum(h-l,np.maximum(abs(h-np.r_[c[0],c[:-1]]),abs(l-np.r_[c[0],c[:-1]]))); tr[0]=h[0]-l[0]
    a=np.full(len(c),np.nan); 
    if len(c)>=n:
        a[n-1]=tr[:n].mean()
        for i in range(n,len(c)): a[i]=(a[i-1]*(n-1)+tr[i])/n
    return a
def st_mql(b,F,L=10):  # bản dịch CalcSupertrend: -1 tăng, +1 giảm
    h,l,c=b.high.values,b.low.values,b.close.values; a=atr_rma(h,l,c,L); n=len(c)
    d=np.ones(n,int); pu=pl=ps=0.0
    for i in range(n):
        if np.isnan(a[i]): continue
        src=(h[i]+l[i])/2; up=src+F*a[i]; lo=src-F*a[i]; pc=c[i-1] if i>0 else c[i]
        lo=lo if (lo>pl or pc<pl) else pl; up=up if (up<pu or pc>pu) else pu
        if i==0 or np.isnan(a[i-1]): dd=1
        elif ps==pu: dd=-1 if c[i]>up else 1
        else: dd=1 if c[i]<lo else -1
        d[i]=dd; line=lo if dd==-1 else up; pu,pl,ps=up,lo,line
    return d
for a,F,sl,ref in [('btc',2,2,240),('eth',2,2,None),('xau',3,3,180)]:
    m=m15(a); b=build(m,45); d=st_mql(b,F)
    fu=np.r_[False,(d[1:]<0)&(d[:-1]>0)]; fd=np.r_[False,(d[1:]>0)&(d[:-1]<0)]
    fl=np.where(fu,1,np.where(fd,-1,0))
    if ref:
        rb=build(m,ref); rd=st_mql(rb,3.0); rdir=pd.Series(rd,rb.index)
        keys=b.index.values-b.index.values%(ref*60)
        prev=rdir.shift(1).reindex(keys).values   # nến quy chiếu trước nến chứa giờ mở nến lướt
        ok=np.where(fl==1,prev==-1,np.where(fl==-1,prev==1,False))
        sig=np.where(ok,fl,0); ctr=int(((fl!=0)&~ok).sum())
    else: sig=fl; ctr=0
    df=b.copy(); df.index=pd.to_datetime(df.index,unit='s',utc=True); df['volume']=0
    t=pd.DataFrame(run(df,'xau' if a=='xau' else 'btc',sig.astype(int),fl.astype(int),stop_atr=sl,tag=a)); t=t[(t.t>='2020-01-01')&(t.t<'2026-11-13')]
    # s59 v3.2 mốc 0
    d2=rs2(m,45); st=supertrend(d2,10,F).values; fl2=np.sign(np.diff(st,prepend=st[0])).astype(int)
    if ref:
        hr=rs2(m,ref); f=htf(d2,hr,supertrend(hr,10,3)).fillna(0).values; sig2=np.where(f==fl2,fl2,0)
    else: sig2=fl2
    t2=pd.DataFrame(run(d2,'xau' if a=='xau' else 'btc',sig2.astype(int),fl2,stop_atr=sl,tag=a)); t2=t2[(t2.t>='2020-01-01')&(t2.t<'2026-11-13')]
    s1=set(pd.to_datetime(t.t)); s2=set(pd.to_datetime(t2.t))
    print(f'{a}: robot {len(t)} lệnh {t.R.sum():+.1f}R | s59 {len(t2)} lệnh {t2.R.sum():+.1f}R | trùng giờ vào {len(s1&s2)} ({100*len(s1&s2)/max(len(s2),1):.1f}%) | báo ngược QC {ctr}',flush=True)
