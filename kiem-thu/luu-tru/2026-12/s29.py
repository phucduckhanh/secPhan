# s29: tài khoản tiền mặt cổ phiếu VN (không ký quỹ), 1%/lệnh, tối đa 12 mã, chỉ MUA vs cả hai chiều (BÁN hàng có sẵn)
from eng import *
from s1 import supertrend
import s16, pickle
from s28 import ohlc, syms
out={}
for side in ['buy','both']:
    for F in [2.5,3,3.5]:
        tr=[]
        for t in syms:
            if t=='VIC': continue
            df=ohlc(t); fl=np.sign(supertrend(df,10,F).diff().fillna(0)).values.astype(int)
            sig=np.where(fl==1,1,0) if side=='buy' else fl
            tr+=run(df,'vn',sig.astype(int),fl,stop_atr=2,tag='VN '+t)
        out[(side,F)]=tr
        for a,b in [('2012-01-01','2026-12-10'),('2012-01-01','2020-01-01'),('2020-01-01','2026-12-10')]:
            r=s16.sim(tr,0.01,start=a,end=b,maxpos=12,maxmargin=1.0)
            print(f'{side:4s} F{F} {a[:4]}–{b[:4]}: {100*r["cagr"]:6.1f}%/năm sụt {100*r["dd"]:5.1f}% năm tệ {100*r["worst_year"]:6.1f}% bỏ {r["skipped"]}',flush=True)
pickle.dump(out,open('s29.pkl','wb'))
