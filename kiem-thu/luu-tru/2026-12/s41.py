# s41: rổ crypto lướt 45' (Binance 15', tham số như BTC: QC 4 giờ, hệ số 2, SL 2 ATR) + vàng
from eng import *
from s1 import supertrend
from s24 import rs
import s16
def mk(a,Rm=240,F=2,sl=2,start='2018-06-01'):
    m=pd.read_pickle(f'/home/user/btdata/{a}/m15.pkl') if a not in ('xau','btc') else load(a,'m15'); m=m[m.index>=start]
    df=rs(m,45); hr=rs(m,Rm); fR=htf(df,hr,supertrend(hr,10,3)).fillna(0).values.astype(int)
    st=supertrend(df,10,F).values; fl=np.sign(np.diff(st,prepend=st[0])).astype(int)
    return run(df,'xau' if a=='xau' else 'btc',np.where(fR==fl,fl,0).astype(int),fl,stop_atr=sl,tag=a)
def rep(lab,tr,pr=True):
    t=pd.DataFrame(tr); r=s16.sim(tr,0.01,start='2020-01-01',end='2026-11-12',maxpos=12)
    t2=t[t.t>='2020-01-01']; y=t2.groupby(t2.t.dt.year).R.sum().round(0).astype(int).to_dict()
    if pr: print(f'{lab:44s} {len(t2)/6.9:4.0f} lệnh/năm R/lệnh {t2.R.mean():+.2f} | {100*r["cagr"]:6.1f}%/năm sụt {100*r["dd"]:4.1f}% | {y}',flush=True)
    return r
T={'xau':mk('xau',180,3,3,'2020-01-01'),'btc':mk('btc'),'eth':mk('eth')}
for a in ['solusdt','bnbusdt','xrpusdt','dogeusdt','adausdt','linkusdt','avaxusdt']: T[a]=mk(a)
for a,tr in T.items(): rep(a,tr)
cr=['btc','eth','solusdt','bnbusdt','xrpusdt','dogeusdt','adausdt','linkusdt','avaxusdt']
for lab,ks in [('vàng+BTC (hiện tại)',['xau','btc']),('vàng+BTC+ETH',['xau','btc','eth']),('vàng+BTC+ETH+SOL+BNB',['xau','btc','eth','solusdt','bnbusdt']),('vàng + 9 crypto',['xau']+cr),('9 crypto',cr)]:
    for mp in [12]:
        rep(lab,sum([T[k] for k in ks],[]))
print('--- thêm từng mã vào vàng+BTC+ETH')
base=['xau','btc','eth']
for a in ['solusdt','adausdt','avaxusdt','bnbusdt']: rep('vàng+BTC+ETH+'+a,sum([T[k] for k in base+[a]],[]))
rep('vàng+BTC+ETH+SOL+ADA',sum([T[k] for k in base+['solusdt','adausdt']],[]))
