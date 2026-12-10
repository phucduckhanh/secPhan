# s32: tín hiệu nến 15' chỉ lấy khi lệnh 45' (quy chiếu 3h/4h) đang chạy cùng chiều; biến thể "trong vùng khuyến nghị" của lệnh 45'
from eng import *
from s1 import supertrend
from s24 import rs
import pickle, s16
P={'xau':(180,3,3),'btc':(240,2,2)}   # quy chiếu, hệ số, SL
def build(a):
    m=load(a,'m15'); m=m[m.index>=('2018-06-01' if a=='btc' else '2020-01-01')]
    Rm,F,sl=P[a]; tg='vàng ' if a=='xau' else 'BTC '
    d45=rs(m,45); hr=rs(m,Rm)
    fl45=np.sign(supertrend(d45,10,F).diff().fillna(0)).values.astype(int)
    fR=htf(d45,hr,supertrend(hr,10,3)).values
    t45=run(d45,a,np.where(fR==fl45,fl45,0).astype(int),fl45,stop_atr=sl,tag=tg+'45')
    d15=m; n=len(d15); tc=(d15.index+pd.Timedelta(minutes=15)).values
    act=np.zeros(n,int); e45=np.full(n,np.nan); R45=np.full(n,np.nan)
    for t in t45:
        i0=np.searchsorted(tc,np.datetime64(t['t'].tz_convert(None) if t['t'].tzinfo else t['t']),'left')
        tx=t['tx']+(pd.Timedelta(minutes=45) if t['why']=='sl' else pd.Timedelta(0))   # SL: chỉ biết khi nến 45 đó đóng
        i1=np.searchsorted(tc,np.datetime64(tx.tz_convert(None) if tx.tzinfo else tx),'right')
        act[i0:i1]=t['d']; e45[i0:i1]=t['e']; R45[i0:i1]=t['rp']*t['e']
    fl15=np.sign(supertrend(d15,10,F).diff().fillna(0)).values.astype(int)
    c=d15.close.values; pos=np.where(act!=0,act*(c-e45)/R45,np.nan)   # vị trí giá so lệnh 45' (R)
    out={'45':t45}
    base=np.where((fl15!=0)&(fl15==act),fl15,0)
    zones={'mọi lúc':np.ones(n,bool),'giá tốt hơn giá vào 45 (giữa SL và vào)':pos<=0,'chưa quá TP1 45':pos<=1}
    exitwith=-np.roll(np.where(act==0,0,0),0)
    # thoát cùng lệnh 45: ex[i]=-d khi nến 15 kế tiếp không còn lệnh 45 cùng chiều
    nxt=np.append(act[1:],0)
    for zn,zm in zones.items():
        sig=np.where(zm,base,0).astype(int)
        out[f'15 {zn} · thoát khi 15 lật']=run(d15,a,sig,fl15,stop_atr=sl,tag=tg+'15')
        ex=np.where((act!=0)&(nxt!=act),-act,0).astype(int); ex=np.where(ex!=0,ex,np.where(fl15==-act,0,0))
        out[f'15 {zn} · giữ tới khi 45 thoát']=run(d15,a,sig,ex,stop_atr=sl,tag=tg+'15')
    return out
R={a:build(a) for a in ['xau','btc']}
pickle.dump(R,open('s32.pkl','wb'))
def pr(lab,tr):
    r=s16.sim(tr,0.01,start='2020-01-01',end='2026-11-12',maxpos=12)
    t=pd.DataFrame(tr); y=6.86
    print(f'{lab:62s} {len(t)/y:5.0f} lệnh/năm  R/lệnh {t.R.mean():+.3f}  thắng {100*(t.R>0).mean():3.0f}%  | TK 1%: {100*r["cagr"]:6.1f}%/năm sụt {100*r["dd"]:5.1f}%',flush=True)
for k in R['xau']:
    if k=='45': continue
    pass
pr('CHỈ 45 (v3.0.0) vàng+BTC',R['xau']['45']+R['btc']['45'])
for k in R['xau']:
    if k=='45': continue
    tr15=R['xau'][k]+R['btc'][k]
    pr('CHỈ '+k,tr15)
    pr('45 + '+k,R['xau']['45']+R['btc']['45']+tr15)
for a in ['xau','btc']:
    print('---',a); pr(' 45',R[a]['45'])
    for k in R[a]:
        if k!='45': pr(' '+k,R[a][k])
