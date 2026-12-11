# s37: khung quy chiếu nhanh hơn cho lướt 45' (BTC hệ số 2 SL 2; vàng hệ số 3 SL 3)
from eng import *
from s1 import supertrend
from s24 import rs
import s16
for a,F,sl in [('btc',2,2),('xau',3,3)]:
    m=load(a,'m15'); m=m[m.index>=('2018-06-01' if a=='btc' else '2020-01-01')]
    df=rs(m,45); st=supertrend(df,10,F).values; fl=np.sign(np.diff(st,prepend=st[0])).astype(int)
    for Rm in [90,120,180,240,360]:
        hr=rs(m,Rm); fR=htf(df,hr,supertrend(hr,10,3)).fillna(0).values.astype(int)
        tr=run(df,a,np.where(fR==fl,fl,0).astype(int),fl,stop_atr=sl,tag=a); t=pd.DataFrame(tr)
        r=s16.sim(tr,0.01,start='2020-01-01',end='2026-11-12',maxpos=12)
        y=t.groupby(t.t.dt.year).R.sum().round(0).astype(int).to_dict()
        print(f'{a} QC {Rm:3d}p: {len(t)/6.9:4.0f} lệnh/năm R/lệnh {t.R.mean():+.3f} | {100*r["cagr"]:5.1f}%/năm sụt {100*r["dd"]:4.1f}% | R theo năm {y}',flush=True)
