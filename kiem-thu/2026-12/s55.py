# s55: lệnh BỊ BỎ vì ngược quy chiếu (45' đổi chiều nhưng QC ngược) — nếu vào thì lời lỗ ra sao? BTC/ETH (QC 4h, hs 2, SL 2), vàng (QC 3h, hs 3, SL 3)
from eng import *
from s1 import supertrend
from s24 import rs
import s16
def mk(a,Rm,F,sl,start):
    m=pd.read_pickle(f'/home/user/btdata/{a}/m15.pkl') if a not in ('xau','btc') else load(a,'m15'); m=m[m.index>=start]
    df=rs(m,45); hr=rs(m,Rm); fR=htf(df,hr,supertrend(hr,10,3)).fillna(0).values.astype(int)
    st=supertrend(df,10,F).values; fl=np.sign(np.diff(st,prepend=st[0])).astype(int)
    keep=np.where(fR==fl,fl,0).astype(int); skip=np.where((fl!=0)&(fR!=fl),fl,0).astype(int)
    ast='xau' if a=='xau' else 'btc'
    return run(df,ast,keep,fl,stop_atr=sl,tag=a), run(df,ast,skip,fl,stop_atr=sl,tag=a), run(df,ast,fl,fl,stop_atr=sl,tag=a)
P={'btc':(240,2,2,'2018-06-01'),'eth':(240,2,2,'2018-06-01'),'xau':(180,3,3,'2020-01-01')}
K={};Sk={};A={}
for a,p in P.items():
    K[a],Sk[a],A[a]=mk(a,*p)
def f(tr):
    t=pd.DataFrame(tr); t=t[(t.t>='2020-01-01')&(t.t<'2026-11-13')]; return t
for a in P:
    k=f(K[a]); s=f(Sk[a])
    print(f'{a}: GIỮ {len(k)} lệnh thắng {100*(k.R>0).mean():.0f}% tổng {k.R.sum():+.0f}R lớn nhất {k.R.max():.1f}R | BỎ {len(s)} lệnh thắng {100*(s.R>0).mean():.0f}% tổng {s.R.sum():+.0f}R TB {s.R.mean():+.3f}R lớn nhất {s.R.max():.1f}R; lệnh bỏ ≥5R: {(s.R>=5).sum()} (cộng {s.R[s.R>=5].sum():.0f}R)',flush=True)
    print('   BỎ theo năm', s.groupby(s.t.dt.year).R.sum().round(0).astype(int).to_dict())
b=f(Sk['btc']); print('BTC lệnh bỏ 12/2026:'); print(b[b.t>='2026-12-01'][['t','tx','R']].to_string())
for lab,tr in [('chỉ lệnh GIỮ (hiện tại)',sum(K.values(),[])),('vào TẤT CẢ (bỏ quy chiếu)',sum(A.values(),[]))]:
    r=s16.sim(tr,0.01,start='2020-01-01',end='2026-11-12',maxpos=12); t=f(tr)
    print(f'{lab:28s}: {len(t)} lệnh tổng {t.R.sum():+.0f}R | 1%/lệnh lãi kép {100*r["cagr"]:.0f}%/năm sụt {100*r["dd"]:.0f}%',flush=True)
