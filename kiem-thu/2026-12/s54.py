# s54: CP VN + CP Mỹ nến ngày: lọc hướng khung TUẦN / THÁNG (Supertrend 10,3 hoặc EMA) so với không lọc. 1%/lệnh, tối đa 12 mã, 2012–11/2026.
from eng import *
from s1 import supertrend
from lib import ema
import s16, glob
import s28
def filters(df):
    w=df.resample('W-FRI').agg({'open':'first','high':'max','low':'min','close':'last','volume':'sum'}).dropna()
    m=df.resample('ME').agg({'open':'first','high':'max','low':'min','close':'last','volume':'sum'}).dropna()
    W=htf(df,w,supertrend(w,10,3)).values; M=htf(df,m,supertrend(m,10,3)).values
    WE=htf(df,w,np.sign(w.close-ema(w.close,20))).values; ME=htf(df,m,np.sign(m.close-ema(m.close,10))).values
    return {'không lọc':None,'tuần ST':W,'tháng ST':M,'tuần+tháng ST':np.where(W==M,W,0),'tuần EMA20':WE,'tháng EMA10':ME}
US={}
for f in glob.glob('/home/user/usst/n*/*/*.csv'):
    x=pd.read_csv(f,parse_dates=['Date']).set_index('Date')[['Open','High','Low','Close','Volume']]
    x.columns=['open','high','low','close','volume']; US[f.split('/')[-2]]=x[x.index>='2010-01-01'].dropna()
VN={t:s28.ohlc(t) for t in s28.syms if t!='VIC'}
cfg={'CP VN':(VN,'vn',3.0,1.0),'CP Mỹ':(US,'stk',3.5,0.5)}
for mk,(S,asset,F,mm) in cfg.items():
    res={}
    for sym,df in S.items():
        fl=np.sign(supertrend(df,10,F).diff().fillna(0)).values.astype(int)
        for fn,fv in filters(df).items():
            base=fl if fv is None else np.where(fv==fl,fl,0)
            for side in ['hai chiều','chỉ MUA']:
                sig=(np.where(base==1,1,0) if side=='chỉ MUA' else base).astype(int)
                res.setdefault((fn,side),[]).extend(run(df,asset,sig,fl,stop_atr=2,tag=('VN ' if asset=='vn' else 'US ')+sym))
    print(f'=== {mk} ({len(S)} mã), Supertrend ngày 10/{F}, SL 2 ATR, thoát khi Supertrend ngày đổi chiều',flush=True)
    for (fn,side),tr in res.items():
        t=pd.DataFrame(tr); t=t[(t.t>='2012-01-01')]
        r=s16.sim(tr,0.01,start='2012-01-01',end='2026-11-12',maxpos=12,maxmargin=mm)
        r2=s16.sim(tr,0.01,start='2020-01-01',end='2026-11-12',maxpos=12,maxmargin=mm)
        print(f'{side:9s} {fn:14s}: lệnh {len(t):5d} thắng {100*(t.R>0).mean():3.0f}% tổng {t.R.sum():7.1f}R TB {t.R.mean():5.2f}R | 2012–26 {100*r["cagr"]:5.1f}%/năm sụt {100*r["dd"]:4.1f}% năm tệ {100*r["worst_year"]:6.1f}% | 2020–26 {100*r2["cagr"]:5.1f}%/năm sụt {100*r2["dd"]:4.1f}%',flush=True)
