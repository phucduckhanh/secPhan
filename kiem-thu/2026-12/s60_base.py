# s58: độ nhạy theo mốc nến 45' (lệch 0/15/30 phút) — BTC, ETH, vàng 2020–11/2026, cộng R sau phí
from eng import *
from s1 import supertrend
import s16
def rs2(m,mins,off):
    return m.resample(f'{mins}min',origin='start_day',offset=f'{off}min').agg({'open':'first','high':'max','low':'min','close':'last','volume':'sum'}).dropna()
def mk(a,Rm,F,sl,start,off):
    m=pd.read_pickle(f'/home/user/btdata/{a}/m15.pkl') if a not in ('xau','btc') else load(a,'m15'); m=m[m.index>=start]
    df=rs2(m,45,off); hr=rs2(m,Rm,0); fR=htf(df,hr,supertrend(hr,10,3)).fillna(0).values.astype(int)
    st=supertrend(df,10,F).values; fl=np.sign(np.diff(st,prepend=st[0])).astype(int)
    keep=np.where(fR==fl,fl,0).astype(int)
    return run(df,'xau' if a=='xau' else 'btc',keep,fl,stop_atr=sl,tag=a)
