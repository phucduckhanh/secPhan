# s28: cổ phiếu Việt Nam nến ngày (dữ liệu chỉ có giá đóng cửa đã điều chỉnh, 2010–12/2026, kho công khai FTU-kudo/PE_PB_HOSE_stocks)
# Ghép nến xấp xỉ: mở = đóng hôm trước, cao/thấp = max/min(mở, đóng). Phí khứ hồi 0,3% (phí + thuế bán).
import lib2; lib2.REVX[0]=True
from lib2 import *
from s1 import supertrend
import pandas as pd, numpy as np, multiprocessing as mp
lib2.COST['vn']=lambda c: c*0.003
d=pd.read_parquet('/home/user/vnd/r1/data/ticker_history.parquet')[['date','ticker','close','shares']]
last=d[d.date==d.date.max()].assign(cap=lambda x:x.close*x.shares).sort_values('cap',ascending=False)
first_ok=d.groupby('ticker').date.min()
top=[t for t in last.ticker if first_ok.get(t,pd.Timestamp('2030'))<=pd.Timestamp('2012-01-01')][:30]
WATCH=['SSI','HPG','FPT','VCB']
syms=list(dict.fromkeys(top+[w for w in WATCH if w in set(d.ticker)]))
def ohlc(t):
    x=d[d.ticker==t].set_index('date').close.astype(float).dropna()
    x=x[x>0]
    o=x.shift(1).fillna(x); df=pd.DataFrame({'open':o,'close':x}); df['high']=df.max(axis=1); df['low']=df[['open','close']].min(axis=1); df['volume']=1.0
    return df
def job(t):
    df=ohlc(t); rows=[]
    w=df.resample('W-FRI').agg({'open':'first','high':'max','low':'min','close':'last','volume':'sum'}).dropna()
    filt={'none':None,'W-ST':htf(df,w,supertrend(w,10,3)).values,'W-EMA20':htf(df,w,np.sign(w.close-ema(w.close,20))).values}
    for F in [2.5,3,3.5,4]:
        fl=np.sign(supertrend(df,10,F).diff().fillna(0)).values
        for fn,fv in filt.items():
            base=fl if fv is None else np.where(fv==fl,fl,0)
            for side in ['buy','both']:
                sig=np.where(base==1,1,0) if side=='buy' else base
                for sl in [2,3]:
                    tt=bt(df,'vn',sig,stop_atr=sl,exit_sig=fl)
                    for per,m in [('IS',tt.t<'2020-01-01'),('OOS',tt.t>='2020-01-01')]:
                        x=tt[m]
                        if len(x)==0: continue
                        yrs=10 if per=='IS' else 6.9
                        R=x.R;eq=R.cumsum()
                        rows.append(dict(sym=t,F=F,filt=fn,side=side,sl=sl,per=per,n=len(x),E=R.mean(),Spy=R.sum()/yrs,DD=(eq.cummax()-eq).max(),
                                         buyS=x[x.d==1].R.sum()/yrs,sellS=x[x.d==-1].R.sum()/yrs))
    return rows
if __name__=='__main__':
    print(len(syms),'mã:',' '.join(syms),flush=True)
    with mp.Pool(4) as p: out=p.map(job,syms)
    r=pd.DataFrame([x for o in out for x in o]); r.to_pickle('s28.pkl')
    g=r.groupby(['F','filt','side','sl','per']).agg(Spy=('Spy','mean'),pos=('Spy',lambda s:(s>0).mean()),E=('E','mean'),buyS=('buyS','mean'),sellS=('sellS','mean'),DD=('DD','mean')).unstack('per')
    g.columns=[a+'_'+b for a,b in g.columns]
    g['minS']=g[['Spy_IS','Spy_OOS']].min(axis=1)
    pd.set_option('display.width',250)
    print(g.sort_values('minS',ascending=False).round(2).head(15).to_string())
    print('--- chỉ MUA vs cả hai, cấu hình như CP Mỹ (10/3.5, SL2, không lọc)')
    print(g.loc[(3.5,'none',slice(None),2)].round(2).to_string())
