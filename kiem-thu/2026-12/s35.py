# s35: lọc khối lượng (vol) cho tín hiệu 45' v3: chỉ vào khi vol nến tín hiệu > k x SMA20 vol
from eng import *
from s1 import supertrend
from s24 import rs
import s16
P={'xau':(180,3,3),'btc':(240,2,2)}
S={}
for a in ['xau','btc']:
    m=load(a,'m15'); m=m[m.index>=('2018-06-01' if a=='btc' else '2020-01-01')]
    Rm,F,sl=P[a]; df=rs(m,45); hr=rs(m,Rm); fR=htf(df,hr,supertrend(hr,10,3)).values
    fl=np.sign(supertrend(df,10,F).diff().fillna(0)).values.astype(int); base=np.where(fR==fl,fl,0)
    vr=(df.volume/df.volume.rolling(20).mean()).values
    S[a]=(df,base,fl,sl,vr)
for lab,k in [('không lọc vol (hiện tại)',0),('vol > 0,8 x TB20',0.8),('vol > TB20',1.0),('vol > 1,5 x TB20',1.5),('vol < TB20 (ngược lại)',-1)]:
    tr={}
    for a,(df,base,fl,sl,vr) in S.items():
        ok=np.ones(len(vr),bool) if k==0 else (vr<1 if k<0 else vr>k)
        tr[a]=run(df,a,np.where(ok,base,0).astype(int),fl,stop_atr=sl,tag=a)
    both=tr['xau']+tr['btc']; t=pd.DataFrame(both)
    r=s16.sim(both,0.01,start='2020-01-01',end='2026-11-12',maxpos=12)
    rx=s16.sim(tr['xau'],0.01,start='2020-01-01',end='2026-11-12',maxpos=12); rb=s16.sim(tr['btc'],0.01,start='2020-01-01',end='2026-11-12',maxpos=12)
    print(f'{lab:28s} {len(t)/6.9:4.0f} lệnh/năm R/lệnh {t.R.mean():+.3f} | vàng+BTC {100*r["cagr"]:5.1f}%/năm sụt {100*r["dd"]:4.1f}% | vàng {100*rx["cagr"]:5.1f}%/{100*rx["dd"]:4.1f}% | BTC {100*rb["cagr"]:5.1f}%/{100*rb["dd"]:4.1f}%',flush=True)
