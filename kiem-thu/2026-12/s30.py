# s30: cổ phiếu VN lướt trong phiên (giả thuyết có hàng sẵn / 2 tài khoản => đánh 2 chiều), nến 1 phút VNDirect 31/12/2025–09/12/2026
# Khung lướt 15/30/45/60 phút + nến ngày, quy chiếu Supertrend(10,3) khung cao hơn (hoặc không), giữ tới khi Supertrend lật, SL 2 ATR
import lib2; lib2.REVX[0]=True
from lib2 import *
from s1 import supertrend
import pandas as pd, numpy as np, multiprocessing as mp, glob, os, sys
COSTRT=float(os.environ.get('COSTRT','0.003'))
lib2.COST['vn']=lambda c: c*COSTRT
SYM=[os.path.basename(f)[:-8] for f in sorted(glob.glob('/home/user/vnd/m1/*.parquet'))]
def rs(m,mins):
    rule='1D' if mins=='D' else f'{mins}min'
    return m.resample(rule,origin='start_day').agg({'open':'first','high':'max','low':'min','close':'last','volume':'sum'}).dropna()
def job(s):
    m=pd.read_parquet(f'/home/user/vnd/m1/{s}.parquet'); m.index=m.index.tz_localize(None)
    rows=[]
    for D in [15,30,45,60,'D']:
        df=rs(m,D)
        refs={'none':None}
        for Rm in [60,180,'D']:
            if D=='D' or (Rm!='D' and Rm<=D): continue
            hr=rs(m,Rm); refs[f'{Rm}']=htf(df,hr,supertrend(hr,10,3)).values
        for rn,fR in refs.items():
            for F in [2,2.5,3]:
                fl=np.sign(supertrend(df,10,F).diff().fillna(0)).values
                for side in ['both','buy']:
                    sig=fl if fR is None else np.where(fR==fl,fl,0)
                    if side=='buy': sig=np.where(sig==1,1,0)
                    t=bt(df,'vn',sig,stop_atr=2,exit_sig=fl)
                    t=t[t.t>='2026-01-15']
                    R=t.R; eq=R.cumsum()
                    rows.append(dict(s=s,D=str(D),ref=rn,F=F,side=side,n=len(t),S=R.sum(),E=R.mean() if len(t) else 0,
                        Sb=t[t.d==1].R.sum(),Ss=t[t.d==-1].R.sum(),DD=(eq.cummax()-eq).max() if len(t) else 0))
    return rows
if __name__=='__main__':
    with mp.Pool(4) as p: out=p.map(job,SYM)
    r=pd.DataFrame([x for o in out for x in o]); r.to_pickle(f's30_{COSTRT}.pkl')
    g=r.groupby(['D','ref','F','side']).agg(n=('n','mean'),S=('S','mean'),Sb=('Sb','mean'),Ss=('Ss','mean'),DD=('DD','mean'),win=('S',lambda x:(x>0).mean())).reset_index()
    pd.set_option('display.width',200); pd.set_option('display.max_rows',500)
    print(f'{len(SYM)} mã, phí khứ hồi {COSTRT*100}%, R cộng dồn ~11 tháng/mã (trung bình), win = tỉ lệ mã có lời')
    print(g.sort_values(['D','ref','F','side']).round(2).to_string(index=False))
