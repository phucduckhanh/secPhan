# s39: chấp nhận lỗ để giữ nhịp lớn — SL rộng hơn, thoát chậm hơn (vào lệnh như hiện tại: 45' đổi chiều cùng QC)
from eng import *
from s1 import supertrend
from s24 import rs
import s16
P={'xau':(180,3,3),'btc':(240,2,2)}
D={}
for a in ['xau','btc']:
    m=load(a,'m15'); m=m[m.index>=('2018-06-01' if a=='btc' else '2020-01-01')]
    Rm,F,sl=P[a]; df=rs(m,45); hr=rs(m,Rm); fR=htf(df,hr,supertrend(hr,10,3)).fillna(0).values.astype(int)
    st=supertrend(df,10,F).values.astype(int); fl=np.sign(np.diff(st,prepend=st[0])).astype(int)
    sig=np.where(fR==fl,fl,0).astype(int)
    def flips(f):
        s=supertrend(df,10,f).values; return np.sign(np.diff(s,prepend=s[0])).astype(int)
    D[a]=dict(df=df,sig=sig,fl=fl,st=st,fR=fR,sl=sl,F=F,flips=flips)
V=[('Hiện tại (thoát khi 45\' đổi chiều, SL theo mã)',lambda d:(d['fl'],d['sl'])),
   ('SL rộng gấp 1,5',lambda d:(d['fl'],d['sl']*1.5)),
   ('SL rộng gấp 2',lambda d:(d['fl'],d['sl']*2)),
   ('Thoát bằng Supertrend 45\' hệ số +1',lambda d:(d['flips'](d['F']+1),d['sl'])),
   ('Thoát bằng Supertrend 45\' hệ số +2',lambda d:(d['flips'](d['F']+2),d['sl'])),
   ('Thoát khi 45\' VÀ quy chiếu cùng ngược lệnh',lambda d:(np.where(d['st']==d['fR'],d['st'],0).astype(int),d['sl'])),
   ('Thoát khi 45\' VÀ QC ngược, SL gấp 2',lambda d:(np.where(d['st']==d['fR'],d['st'],0).astype(int),d['sl']*2)),
   ('Chỉ thoát khi quy chiếu đổi chiều',lambda d:(d['fR'],d['sl'])),
   ('Chỉ thoát khi QC đổi chiều, SL gấp 2',lambda d:(d['fR'],d['sl']*2))]
for lab,f in V:
    tr={}
    for a,d in D.items():
        ex,sl=f(d); tr[a]=run(d['df'],a,d['sig'],ex,stop_atr=sl,tag=a)
    both=tr['xau']+tr['btc']; t=pd.DataFrame(both)
    r=s16.sim(both,0.01,start='2020-01-01',end='2026-11-12',maxpos=12)
    rx=s16.sim(tr['xau'],0.01,start='2020-01-01',end='2026-11-12',maxpos=12); rb=s16.sim(tr['btc'],0.01,start='2020-01-01',end='2026-11-12',maxpos=12)
    print(f'{lab:46s} {len(t)/7.5:4.0f} lệnh/năm thắng {100*(t.R>0).mean():.0f}% R/lệnh {t.R.mean():+.2f} | vàng+BTC {100*r["cagr"]:5.1f}%/năm sụt {100*r["dd"]:4.1f}% | vàng {100*rx["cagr"]:5.1f}/{100*rx["dd"]:4.1f} | BTC {100*rb["cagr"]:5.1f}/{100*rb["dd"]:4.1f}',flush=True)
