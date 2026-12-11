import numpy as np, pandas as pd
from lib import *
def secphan(df,htf,swing=10,buf=0.2,slmin=0.7,slmax=2.5,minscore=60,allow_sell=True,use_dmi=True,extra_buy=None,extra_sell=None):
    c,o,h,l=df.close,df.open,df.high,df.low
    eF,eS,eT=ema(c,21),ema(c,50),ema(c,200); A=atr(df); Aavg=A.rolling(100).mean(); R=rsi(c)
    pdi,mdi,adx=dmi(df)
    hc=htf_map(df,htf,'close'); he=htf_map(df,htf.assign(e=ema(htf.close,50)),'e')
    hU=hc>he; hD=hc<he
    rng=(h-l); body=np.where(rng>0,(c-o).abs()/rng*100,0); body=pd.Series(body,df.index)
    volOk=(A>Aavg*0.7)&(A<Aavg*2)
    lw=l.rolling(5).min(); hw=h.rolling(5).max(); sLo=l.rolling(swing).min(); sHi=h.rolling(swing).max()
    tB=lw<=eF+0.1*A; dB=lw<=eS; tS=hw>=eF-0.1*A; dS=hw>=eS
    trB=(c>o)&(c>eF)&(c>h.shift(1))&(body>=50); trS=(c<o)&(c<eF)&(c<l.shift(1))&(body>=50)
    rB=(R>=45)&(R<=70); rS=(R>=30)&(R<=55)
    def score(hOk,full,part,side,deep,rOk):
        return hOk*25+np.where(full,20,np.where(part,10,0))+side*10+np.where(deep,10,5)+np.where(body>=70,15,np.where(body>=50,10,0))+rOk*10+volOk*10
    sB=score(hU,(eF>eS)&(eS>eT),eF>eS,c>eT,dB,rB); sS=score(hD,(eF<eS)&(eS<eT),eF<eS,c<eT,dS,rS)
    buy=tB&trB&(eF>eS)&(sB>=minscore)&((pdi>mdi) if use_dmi else True)
    sell=tS&trS&(eF<eS)&(sS>=minscore)&((mdi>pdi) if use_dmi else True)&~buy
    if not allow_sell: sell=sell&False
    if extra_buy is not None: buy=buy&extra_buy
    if extra_sell is not None: sell=sell&extra_sell
    sig=np.where(buy,1,np.where(sell,-1,0))
    raw=np.where(sig==1,c-(sLo-buf*A),(sHi+buf*A)-c)
    sld=np.clip(raw,slmin*A,slmax*A)
    return sig,sld.values if hasattr(sld,'values') else sld
