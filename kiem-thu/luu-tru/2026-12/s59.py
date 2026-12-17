# s59: so các bản secPhan trên cùng dữ liệu BTC/ETH/vàng 2020–11/2026, cộng R sau phí, thử nhiều mốc nến (độ bền)
from eng import *
from s1 import supertrend
from lib import ema
def rs2(m,mins,off):
    return m.resample(f'{mins}min',origin='start_day',offset=f'{off}min').agg({'open':'first','high':'max','low':'min','close':'last','volume':'sum'}).dropna()
M={}
def m15(a):
    if a not in M:
        m=pd.read_pickle(f'/home/user/btdata/{a}/m15.pkl') if a not in ('xau','btc') else load(a,'m15'); M[a]=m[m.index>=('2020-01-01' if a=='xau' else '2018-06-01')]
    return M[a]
def strat(a,tf,off,F,sl,filt,refTf=None):
    m=m15(a); df=rs2(m,tf,off); ast='xau' if a=='xau' else 'btc'
    st=supertrend(df,10,F).values; fl=np.sign(np.diff(st,prepend=st[0])).astype(int)
    if filt=='none': sig=fl
    elif filt.startswith('ema'):
        d=m.resample('1D').agg({'open':'first','high':'max','low':'min','close':'last','volume':'sum'}).dropna()
        f=htf(df,d,np.sign(d.close-ema(d.close,int(filt[3:])))).fillna(0).values
        sig=np.where(f==fl,fl,0)
    elif filt=='qc':
        hr=rs2(m,refTf,0); f=htf(df,hr,supertrend(hr,10,3)).fillna(0).values
        sig=np.where(f==fl,fl,0)
    t=pd.DataFrame(run(df,ast,sig.astype(int),fl,stop_atr=sl,tag=a)); t=t[(t.t>='2020-01-01')&(t.t<'2026-11-13')]
    c=t.sort_values('t').R.cumsum(); dd=(c.cummax().clip(lower=0)-c).max()
    return t.R.sum(),len(t),dd
V={
 'v2.0 (1h, EMA50 ngày, hs3, SL3)': lambda a:(60,[0,15,30,45],3,3,'ema50',None),
 'v2.4 vàng 1h EMA100 / crypto 1h hs2': lambda a:(60,[0,15,30,45],3 if a=='xau' else 2,3,'ema100' if a=='xau' else 'ema50',None),
 'v2.4 crypto 4h hs2.5 SL2 không lọc': lambda a:(240,[0,60,120,180],3 if a=='xau' else 2.5,3 if a=='xau' else 2,'ema100' if a=='xau' else 'none',None),
 'v3.1 (45\', QC 3h/4h)': lambda a:(45,[0,15,30],3 if a=='xau' else 2,3 if a=='xau' else 2,'qc',180 if a=='xau' else 240),
 'v3.2 đề xuất (ETH bỏ QC)': lambda a:(45,[0,15,30],3 if a=='xau' else 2,3 if a=='xau' else 2,'none' if a=='eth' else 'qc',180 if a=='xau' else 240),
 '1h + QC 4h (thử)': lambda a:(60,[0,15,30,45],3 if a=='xau' else 2,3 if a=='xau' else 2,'qc',240),
}
for name,fn in V.items():
    row=[];tot=[]
    for a in ['btc','eth','xau']:
        tf,offs,F,sl,filt,ref=fn(a)
        rr=[strat(a,tf,o,F,sl,filt,ref) for o in offs]
        R=[x[0] for x in rr]; tot.append(R)
        row.append(f'{a} TB {np.mean(R):+.0f}R (thấp {min(R):+.0f}, cao {max(R):+.0f}) {np.mean([x[1] for x in rr]):.0f} lệnh sụt {np.mean([x[2] for x in rr]):.0f}R')
    s=np.mean([np.mean(r) for r in tot])*3; mn=sum(min(r) for r in tot)
    print(f'{name}: TỔNG TB {s:+.0f}R (xấu nhất {mn:+.0f}R) | '+' | '.join(row),flush=True)
