from strat import *
def er(c,n): return (c-c.shift(n)).abs()/c.diff().abs().rolling(n).sum()
def sweep(df,htf,N=20,buf=0.1,trend=True,both=True):
    c,o,h,l=df.close,df.open,df.high,df.low; A=atr(df)
    pl=l.shift(1).rolling(N).min(); ph=h.shift(1).rolling(N).max()
    buy=(l<pl)&(c>pl)&(c>o)
    sell=(h>ph)&(c<ph)&(c<o)
    if trend:
        he=htf_map(df,htf.assign(e=ema(htf.close,50)),'e'); hc=htf_map(df,htf,'close')
        buy&=hc>he; sell&=hc<he
    if not both: sell&=False
    sig=np.where(buy,1,np.where(sell,-1,0))
    sld=np.where(sig==1,c-(l-buf*A),(h+buf*A)-c); sld=np.maximum(sld,0.3*A)
    return sig,sld
def donch(df,N=20,both=True,htf=None):
    c,h,l=df.close,df.high,df.low; A=atr(df)
    up=c>h.shift(1).rolling(N).max(); dn=c<l.shift(1).rolling(N).min()
    if htf is not None:
        he=htf_map(df,htf.assign(e=ema(htf.close,50)),'e'); hc=htf_map(df,htf,'close'); up&=hc>he; dn&=hc<he
    if not both: dn&=False
    sig=np.where(up,1,np.where(dn,-1,0)); sld=(2*A).values
    return sig,sld
