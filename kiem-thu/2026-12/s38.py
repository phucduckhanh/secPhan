# s38: BTC nến ngày (secPhan chế độ nến ngày) so với lướt 45' QC 4 giờ
from eng import *
from s1 import supertrend
from s24 import rs
import s16
m=load('btc','m15'); m=m[m.index>='2018-06-01']
def ev(lab,df,F,sl,sig=None):
    st=supertrend(df,10,F).values; fl=np.sign(np.diff(st,prepend=st[0])).astype(int)
    s=fl if sig is None else sig(df,fl)
    tr=run(df,'btc',s.astype(int),fl,stop_atr=sl,tag='BTC'); t=pd.DataFrame(tr)
    r=s16.sim(tr,0.01,start='2020-01-01',end='2026-11-12',maxpos=12)
    y=t.groupby(t.t.dt.year).R.sum().round(0).astype(int).to_dict()
    print(f'{lab:34s} {len(t)/8.4:4.0f} lệnh/năm thắng {100*(t.R>0).mean():.0f}% R/lệnh {t.R.mean():+.2f} | {100*r["cagr"]:5.1f}%/năm sụt {100*r["dd"]:4.1f}% | {y}',flush=True)
d=rs(m,1440)
for F in [2.5,3.0]:
    for sl in [2,3]: ev(f'Ngày hệ số {F} SL {sl}',d,F,sl)
df=rs(m,45); hr=rs(m,240); fR=htf(df,hr,supertrend(hr,10,3)).fillna(0).values.astype(int)
ev("Lướt 45' QC 4h (hiện tại)",df,2,2,lambda df,fl: np.where(fR==fl,fl,0))
