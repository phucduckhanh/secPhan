# s40: thêm ETH vào rổ lướt 45' (dữ liệu kho công khai parshant231234-eng/ETHUSDT-Historical-Data, Binance 1 phút)
from eng import *
from s1 import supertrend
from s24 import rs
import s16
def mk(a,Rm,F,sl,start):
    m=pd.read_pickle('/home/user/btdata/eth/m15.pkl') if a=='eth' else load(a,'m15'); m=m[m.index>=start]
    df=rs(m,45); hr=rs(m,Rm); fR=htf(df,hr,supertrend(hr,10,3)).fillna(0).values.astype(int)
    st=supertrend(df,10,F).values; fl=np.sign(np.diff(st,prepend=st[0])).astype(int)
    return run(df,'btc' if a=='eth' else a,np.where(fR==fl,fl,0).astype(int),fl,stop_atr=sl,tag=a)
def rep(lab,tr):
    t=pd.DataFrame(tr); r=s16.sim(tr,0.01,start='2020-01-01',end='2026-11-12',maxpos=12)
    t2=t[t.t>='2020-01-01']; y=t2.groupby(t2.t.dt.year).R.sum().round(0).astype(int).to_dict()
    print(f'{lab:30s} {len(t2)/6.9:4.0f} lệnh/năm R/lệnh {t2.R.mean():+.2f} | {100*r["cagr"]:5.1f}%/năm sụt {100*r["dd"]:4.1f}% | {y}',flush=True)
E={}
for Rm,F,sl in [(240,2,2),(240,3,2),(180,2,2),(240,2.5,2)]:
    E[(Rm,F,sl)]=mk('eth',Rm,F,sl,'2018-06-01'); rep(f'ETH QC {Rm//60}h hệ số {F} SL {sl}',E[(Rm,F,sl)])
X=mk('xau',180,3,3,'2020-01-01'); B=mk('btc',240,2,2,'2018-06-01')
rep('Vàng + BTC (hiện tại)',X+B)
rep('Vàng + BTC + ETH',X+B+E[(240,2,2)])
rep('BTC + ETH',B+E[(240,2,2)])
