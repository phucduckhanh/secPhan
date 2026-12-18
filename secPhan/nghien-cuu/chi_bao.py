# secPhan 1.0.0 – nghiên cứu: chỉ báo chuẩn (tham số sách) + tín hiệu + thước đo khách quan (KHÔNG dùng lợi nhuận/phí/vốn).
import numpy as np, pandas as pd
ROOT='/mnt/project-files/secphan/du-lieu-vn'

# ---------- dữ liệu ----------
def doc_m1(sym):
    p=f'{ROOT}/fut/{sym}.parquet' if sym.startswith('VN30F') else f'{ROOT}/m1/{sym}.parquet'
    return pd.read_parquet(p)
def gop(m1,phut):
    """Gộp nến 1' thành khung `phut` phút, neo theo từng phiên (sáng / chiều), không gộp qua nghỉ trưa/qua đêm."""
    t=m1.index; d=t.normalize(); hm=t.hour*60+t.minute
    chieu=hm>=12*60
    goc=np.where(chieu,13*60,np.where(hm<9*60+15,9*60,9*60+15))
    k=(hm-goc)//phut
    key=pd.MultiIndex.from_arrays([d,chieu,k])
    g=m1.groupby(key,sort=True)
    x=pd.DataFrame({'open':g.open.first(),'high':g.high.max(),'low':g.low.min(),'close':g.close.last(),'volume':g.volume.sum()})
    x.index=pd.DatetimeIndex(g.apply(lambda z:z.index[0]).tolist())  # thời điểm mở nến (giờ VN)
    return x.sort_index()
def doc_ngay(sym): return pd.read_parquet(f'{ROOT}/ngay/{sym}.parquet')

# ---------- chỉ báo ----------
def ema(s,n): return s.ewm(span=n,adjust=False).mean()
def rma(s,n):
    """Wilder RMA: SMA of first n non-NA observations, then alpha=1/n.

    Pine ta.rma ignores NA source values. No early ewm(first) seed.
    """
    if n < 1: raise ValueError("n must be positive")
    out=np.full(len(s),np.nan); seed=[]; previous=np.nan
    for i,value in enumerate(s.to_numpy(dtype=float)):
        if not np.isnan(value):
            if np.isnan(previous):
                seed.append(value)
                if len(seed)==n: previous=float(np.mean(seed))
            else: previous=(previous*(n-1)+value)/n
        out[i]=previous
    return pd.Series(out,index=s.index,name=s.name)
def atr(d,n=14):
    pc=d.close.shift(); tr=pd.concat([d.high-d.low,(d.high-pc).abs(),(d.low-pc).abs()],axis=1).max(axis=1)
    return rma(tr,n)
def rsi(c,n=14):
    dl=c.diff(); up=rma(dl.clip(lower=0),n); dn=rma((-dl).clip(lower=0),n); return 100-100/(1+up/dn.replace(0,np.nan))
def macd(c,a=12,b=26,s=9):
    m=ema(c,a)-ema(c,b); return m, ema(m,s)
def stoch(d,k=14,sk=3,sd=3):
    ll=d.low.rolling(k).min(); hh=d.high.rolling(k).max(); K=(100*(d.close-ll)/(hh-ll).replace(0,np.nan)).rolling(sk).mean(); return K,K.rolling(sd).mean()
def cci(d,n=20):
    tp=(d.high+d.low+d.close)/3; ma=tp.rolling(n).mean(); md=tp.rolling(n).apply(lambda x:np.abs(x-x.mean()).mean(),raw=True); return (tp-ma)/(0.015*md)
def dmi(d,n=14):
    up=d.high.diff(); dn=-d.low.diff()
    pdm=np.where((up>dn)&(up>0),up,0.0); mdm=np.where((dn>up)&(dn>0),dn,0.0)
    a=atr(d,n); pdi=100*rma(pd.Series(pdm,d.index),n)/a; mdi=100*rma(pd.Series(mdm,d.index),n)/a
    dx=100*(pdi-mdi).abs()/(pdi+mdi).replace(0,np.nan); return pdi,mdi,rma(dx,n)
def supertrend(d,n=10,f=3.0):
    """TradingView published band recurrence; +1=up, -1=down, 0=warm-up.

    Direction uses CURRENT finalized bands, not previous bands.
    Reference: https://www.tradingview.com/support/solutions/43000634738-supertrend/
    This Python implementation is a research reference, not a Pine runtime.
    """
    a=atr(d,n).to_numpy(); hl=((d.high+d.low)/2).to_numpy()
    c=d.close.to_numpy(); N=len(d)
    upper=np.full(N,np.nan); lower=np.full(N,np.nan)
    dr=np.zeros(N,dtype=int); line=np.full(N,np.nan)
    for i in range(N):
        if np.isnan(a[i]): continue
        ub=hl[i]+f*a[i]; lb=hl[i]-f*a[i]
        if i==0 or np.isnan(a[i-1]):
            upper[i]=ub; lower[i]=lb; dr[i]=-1
        else:
            upper[i]=ub if ub<upper[i-1] or c[i-1]>upper[i-1] else upper[i-1]
            lower[i]=lb if lb>lower[i-1] or c[i-1]<lower[i-1] else lower[i-1]
            if line[i-1]==upper[i-1]:
                dr[i]=1 if c[i]>upper[i] else -1
            else:
                dr[i]=-1 if c[i]<lower[i] else 1
        line[i]=lower[i] if dr[i]==1 else upper[i]
    return pd.Series(dr,d.index),pd.Series(line,d.index)
def psar(d,st=0.02,mx=0.2):
    h=d.high.values; l=d.low.values; N=len(d); sar=np.zeros(N); dr=np.ones(N)
    if N<2: return pd.Series(dr,d.index),pd.Series(sar,d.index)
    up=True; af=st; ep=h[0]; sar[0]=l[0]
    for i in range(1,N):
        s=sar[i-1]+af*(ep-sar[i-1])
        if up:
            s=min(s,l[i-1],l[i-2] if i>1 else l[i-1])
            if l[i]<s: up=False; s=ep; ep=l[i]; af=st
            elif h[i]>ep: ep=h[i]; af=min(af+st,mx)
        else:
            s=max(s,h[i-1],h[i-2] if i>1 else h[i-1])
            if h[i]>s: up=True; s=ep; ep=h[i]; af=st
            elif l[i]<ep: ep=l[i]; af=min(af+st,mx)
        sar[i]=s; dr[i]=1 if up else -1
    return pd.Series(dr,d.index),pd.Series(sar,d.index)
def bollinger(c,n=20,k=2.0):
    m=c.rolling(n).mean(); s=c.rolling(n).std(ddof=0); return m,m+k*s,m-k*s
def keltner(d,n=20,k=1.5):
    m=ema(d.close,n); a=atr(d,n); return m,m+k*a,m-k*a
def squeeze(d):
    _,bu,bl=bollinger(d.close,20,2.0); _,ku,kl=keltner(d,20,1.5); on=(bu<ku)&(bl>kl)
    hh=d.high.rolling(20).max(); ll=d.low.rolling(20).min(); base=((hh+ll)/2+d.close.rolling(20).mean())/2
    y=d.close-base; x=np.arange(20)
    mom=y.rolling(20).apply(lambda v:np.polyval(np.polyfit(x,v,1),19),raw=True)
    return on,mom
def aroon(d,n=25):
    au=d.high.rolling(n+1).apply(lambda v:100*np.argmax(v)/n,raw=True); ad=d.low.rolling(n+1).apply(lambda v:100*np.argmin(v)/n,raw=True); return au,ad
def ichimoku(d):
    t=(d.high.rolling(9).max()+d.low.rolling(9).min())/2; k=(d.high.rolling(26).max()+d.low.rolling(26).min())/2
    a=((t+k)/2).shift(26); b=((d.high.rolling(52).max()+d.low.rolling(52).min())/2).shift(26); return t,k,a,b
def wavetrend(d,n1=10,n2=21):
    ap=(d.high+d.low+d.close)/3; esa=ema(ap,n1); dd=ema((ap-esa).abs(),n1); ci=(ap-esa)/(0.015*dd); w1=ema(ci,n2); return w1,w1.rolling(4).mean()
def heikin(d):
    hc=(d.open+d.high+d.low+d.close)/4; ho=hc.copy(); o=d.open.values; c=hc.values; h=np.empty(len(d)); h[0]=(o[0]+d.close.values[0])/2
    for i in range(1,len(d)): h[i]=(h[i-1]+c[i-1])/2
    return pd.Series(h,d.index),hc
def obv(d): return (np.sign(d.close.diff()).fillna(0)*d.volume).cumsum()

# ---------- tín hiệu: +1 MUA, -1 BÁN tại nến đóng, 0 không ----------
def cat(a,b): return ((a>b)&(a.shift()<=b.shift())).astype(int)-((a<b)&(a.shift()>=b.shift())).astype(int)
def lat(dr): return ((dr.diff().fillna(0)!=0)&(dr!=0)&(dr.shift().fillna(0)!=0)).astype(int)*np.sign(dr)
def tin_hieu(d):
    c=d.close; S={}
    S['Supertrend 10/3']=lat(supertrend(d)[0])
    S['EMA 20/50']=cat(ema(c,20),ema(c,50))
    S['EMA 50/200']=cat(ema(c,50),ema(c,200))
    S['Giá cắt EMA 20']=cat(c,ema(c,20))
    m,s=macd(c); S['MACD 12/26/9']=cat(m,s)
    r=rsi(c); S['RSI 14 qua 50']=cat(r,pd.Series(50,d.index))
    S['RSI 14 thoát 30/70']=((r>30)&(r.shift()<=30)).astype(int)-((r<70)&(r.shift()>=70)).astype(int)
    K,D=stoch(d); x=cat(K,D); S['Stochastic 14/3/3 (vùng 20/80)']=x.where(((x>0)&(D<20))|((x<0)&(D>80)),0)
    q=cci(d); S['CCI 20 qua ±100']=((q>100)&(q.shift()<=100)).astype(int)-((q<-100)&(q.shift()>=-100)).astype(int)
    p,mi,adx=dmi(d); x=cat(p,mi); S['DMI 14 (ADX>20)']=x.where(adx>20,0)
    _,bu,bl=bollinger(c); S['Bollinger 20/2 phá dải']=((c>bu)&(c.shift()<=bu.shift())).astype(int)-((c<bl)&(c.shift()>=bl.shift())).astype(int)
    S['Bollinger 20/2 quay vào']=((c>bl)&(c.shift()<=bl.shift())).astype(int)-((c<bu)&(c.shift()>=bu.shift())).astype(int)
    on,mom=squeeze(d); rel=(~on)&on.shift(fill_value=False); S['Squeeze nhả nén']=(rel&(mom>0)).astype(int)-(rel&(mom<0)).astype(int)
    au,ad=aroon(d); S['Aroon 25']=cat(au,ad)
    t,k,a,b=ichimoku(d); top=np.maximum(a,b); bot=np.minimum(a,b); x=cat(t,k); S['Ichimoku TK (ngoài mây)']=x.where(((x>0)&(c>top))|((x<0)&(c<bot)),0)
    S['SAR 0.02/0.2']=lat(psar(d)[0])
    hh=d.high.rolling(20).max().shift(); ll=d.low.rolling(20).min().shift(); S['Phá đỉnh/đáy 20 nến (Dow)']=((c>hh)&(c.shift()<=hh.shift())).astype(int)-((c<ll)&(c.shift()>=ll.shift())).astype(int)
    ho,hc=heikin(d); hdr=np.sign(hc-ho); S['Heikin Ashi đổi màu']=lat(hdr.replace(0,np.nan).ffill().fillna(1))
    w1,w2=wavetrend(d); x=cat(w1,w2); S['WaveTrend (vùng ±53)']=x.where(((x>0)&(w1<-53))|((x<0)&(w1>53)),0)
    o=d.open; body=(c-o).abs(); rng=(d.high-d.low).replace(0,np.nan)
    eng=((c>o)&(c.shift()<o.shift())&(c>=o.shift())&(o<=c.shift())).astype(int)-((c<o)&(c.shift()>o.shift())&(c<=o.shift())&(o>=c.shift())).astype(int)
    S['Nến nhấn chìm']=eng
    lo=np.minimum(o,c)-d.low; up=d.high-np.maximum(o,c)
    S['Nến búa / sao băng']=((lo>2*body)&(up<body)&(c<ema(c,20))).astype(int)-((up>2*body)&(lo<body)&(c>ema(c,20))).astype(int)
    ob=obv(d); S['OBV cắt EMA 20']=cat(ob,ema(ob,20))
    return {k:v.fillna(0).astype(int) for k,v in S.items()}

# ---------- thước đo khách quan ----------
def do(d,sig,H=(5,10,20),mfe_n=20,ws=5):
    """Cho từng tín hiệu: đúng hướng sau H nến, biên thuận/nghịch (ATR) trong mfe_n nến, nhiễu (tín hiệu ngược trong ws nến)."""
    c=d.close.values; hi=d.high.values; lo=d.low.values; a=atr(d).values; s=sig.values; N=len(d); rows=[]
    idx=np.nonzero(s)[0]
    for j,i in enumerate(idx):
        if i+max(H)>=N or np.isnan(a[i]) or a[i]<=0: continue
        dr=s[i]; r={'i':i,'dir':dr}
        for h in H: r[f'dung{h}']=float(np.sign(c[i+h]-c[i])==dr) if c[i+h]!=c[i] else 0.5
        w=slice(i+1,i+1+mfe_n)
        fav=(hi[w].max()-c[i]) if dr>0 else (c[i]-lo[w].min()); adv=(c[i]-lo[w].min()) if dr>0 else (hi[w].max()-c[i])
        r['thuan']=fav/a[i]; r['nghich']=max(adv,0)/a[i]
        nxt=idx[j+1] if j+1<len(idx) else None
        r['nhieu']=float(nxt is not None and nxt-i<=ws and s[nxt]==-dr)
        rows.append(r)
    return pd.DataFrame(rows)
def nen_tang(d,H=(5,10,20),mfe_n=20):
    """Mốc so sánh: vào ở MỌI nến (cả hai chiều) – tín hiệu tốt phải hơn mốc này."""
    s=pd.Series(1,d.index); a=do(d,s,H,mfe_n,0); s2=pd.Series(-1,d.index); b=do(d,s2,H,mfe_n,0); return a,b
