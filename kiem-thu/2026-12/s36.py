# s36: 45' v3 — thêm vào lệnh khi quy chiếu đổi chiều mà 45' đã cùng chiều (vào muộn), so với hiện tại và không quy chiếu
from eng import *
from s1 import supertrend
from s24 import rs
import s16
P={'xau':(180,3,3),'btc':(240,2,2)}
S={}
for a in ['xau','btc']:
    m=load(a,'m15'); m=m[m.index>=('2018-06-01' if a=='btc' else '2020-01-01')]
    Rm,F,sl=P[a]; df=rs(m,45); hr=rs(m,Rm); fR=htf(df,hr,supertrend(hr,10,3)).fillna(0).values.astype(int)
    st=supertrend(df,10,F).values
    fl=np.sign(np.diff(st,prepend=st[0])).astype(int)
    qf=np.sign(np.diff(fR,prepend=fR[0])).astype(int)
    base=np.where(fR==fl,fl,0)
    late=np.where((qf!=0)&(np.sign(st)==np.sign(qf)),np.sign(st),0).astype(int)
    S[a]=(df,base,late,fl,sl)
print('mau st',np.unique(S['btc'][2]))
for lab,mode in [('hiện tại (45 đổi chiều cùng QC)',0),('+ vào khi QC đổi chiều mà 45 đã cùng chiều',1),('chỉ 45 (bỏ QC)',2)]:
    tr={}
    for a,(df,base,late,fl,sl) in S.items():
        sig=base if mode==0 else (np.where(base!=0,base,late) if mode==1 else fl)
        tr[a]=run(df,a,sig.astype(int),fl,stop_atr=sl,tag=a)
    both=tr['xau']+tr['btc']; t=pd.DataFrame(both)
    r=s16.sim(both,0.01,start='2020-01-01',end='2026-11-12',maxpos=12)
    rx=s16.sim(tr['xau'],0.01,start='2020-01-01',end='2026-11-12',maxpos=12); rb=s16.sim(tr['btc'],0.01,start='2020-01-01',end='2026-11-12',maxpos=12)
    tb=pd.DataFrame(tr['btc'])
    print(f'{lab:44s} {len(t)/6.9:4.0f} lệnh/năm R/lệnh {t.R.mean():+.3f} thắng {100*(t.R>0).mean():.0f}% | vàng+BTC {100*r["cagr"]:5.1f}%/năm sụt {100*r["dd"]:4.1f}% | vàng {100*rx["cagr"]:5.1f}%/{100*rx["dd"]:4.1f}% | BTC {100*rb["cagr"]:5.1f}%/{100*rb["dd"]:4.1f}%',flush=True)
