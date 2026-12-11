# s19: BTC 1h — các lệnh bị bộ lọc ngày bỏ qua (ngược xu hướng EMA50 ngày) có đáng vào không?
from eng import *
from s1 import supertrend
btc = load('btc','h1'); btc = btc[btc.index>='2018-06-01']; bd = load('btc','d1'); b4 = load('btc','h4')
F=2; fl = np.sign(supertrend(btc,10,F).diff().fillna(0)).values.astype(int)
fD = htf(btc,bd,np.sign(bd.close-ema(bd.close,50))).values
st4 = htf(btc,b4,supertrend(b4,10,3)).values          # Supertrend 4h đã đóng
stD = htf(btc,bd,supertrend(bd,10,3)).values           # Supertrend ngày đã đóng
e20 = htf(btc,bd,np.sign(bd.close-ema(bd.close,20))).values
v = btc.volume/btc.volume.rolling(20).mean(); hh=btc.high.rolling(50).max().shift(1); ll=btc.low.rolling(50).min().shift(1)
a = atr(btc); c=btc.close
star = np.where(fl==1,(v>1).astype(int)+((hh-c)<2*a).astype(int),(v>1).astype(int)+((c-ll)<2*a).astype(int)).astype(int)
def show(lab, sig):
    tr = run(btc,'btc',sig.astype(int),fl,stop_atr=3)
    A=summ(tr,b='2024-01-01'); B=summ(tr,a='2024-01-01')
    print(f'{lab:48s} IS n/năm={A["n"]/5.6:4.0f} E={A["E"]:+.2f} R/năm={A["Spy"]:+6.1f} DD={A["DD"]:5.1f} | OOS n/năm={B["n"]/2.95:4.0f} E={B["E"]:+.2f} R/năm={B["Spy"]:+6.1f} DD={B["DD"]:5.1f}', flush=True)
    return tr
base = np.where(fD==fl,fl,0)
ctr = np.where((fD!=fl)&(fl!=0),fl,0)
show('v2.4.0 hiện tại (lọc EMA50 ngày)', base)
show('chỉ các lệnh NGƯỢC bị bỏ', ctr)
show('ngược + Supertrend 4h cùng chiều', np.where((ctr!=0)&(st4==ctr),ctr,0))
show('ngược + Supertrend ngày cùng chiều', np.where((ctr!=0)&(stD==ctr),ctr,0))
show('ngược + EMA20 ngày cùng chiều', np.where((ctr!=0)&(e20==ctr),ctr,0))
show('ngược + ★★', np.where((ctr!=0)&(star==2),ctr,0))
show('ngược, chỉ MUA', np.where(ctr==1,1,0))
show('ngược, chỉ MUA + 4h cùng chiều', np.where((ctr==1)&(st4==1),1,0))
print('--- gộp với lệnh gốc')
for lab,add in [('gốc + ngược khi 4h cùng chiều',(ctr!=0)&(st4==ctr)),('gốc + ngược khi ngày ST cùng chiều',(ctr!=0)&(stD==ctr)),
                ('gốc + ngược khi EMA20 ngày cùng chiều',(ctr!=0)&(e20==ctr)),('gốc + ngược ★★',(ctr!=0)&(star==2)),('bỏ lọc (mọi lệnh)',ctr!=0)]:
    show(lab, np.where(add,ctr,base))
