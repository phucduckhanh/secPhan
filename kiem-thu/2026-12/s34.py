# s34: chia TP, chốt từng phần (TP1=1R, TP2=2R, TP3=3R), dời SL về giá vào sau khi chạm mốc; khung 45' (v3) và 15' (lọc 1h+4h)
from eng import *
from s1 import supertrend
from s24 import rs
import pickle, s16
def run_split(df, asset, sig, ex, stop_atr, parts, be_at=None, tag=''):
    """parts: [(mốc R, tỷ lệ)], phần còn lại thoát khi Supertrend lật/SL. be_at: chạm mốc R này thì dời SL về giá vào."""
    o=df.open.values;h=df.high.values;l=df.low.values;c=df.close.values
    A=atr(df).values;n=len(c);idx=df.index
    day=np.asarray(idx.tz_convert(None).normalize()); cf=COSTF[asset]; fr=FIN[asset]
    out=[];i=0
    while i<n-2:
        d=sig[i]
        if d==0 or not np.isfinite(A[i]): i+=1;continue
        j0=i+1;e=o[j0];R=stop_atr*A[i];sl=e-d*R
        left=1.0;bank=0.0;done=[False]*len(parts);path={};j=j0;px=None
        while j<n:
            if (d==1 and l[j]<=sl) or (d==-1 and h[j]>=sl):
                px=sl
                if (d==1 and o[j]<sl) or (d==-1 and o[j]>sl): px=o[j]
                why='sl';break
            for k,(lv,fr_) in enumerate(parts):
                if done[k]: continue
                tp=e+d*lv*R
                if (d==1 and h[j]>=tp) or (d==-1 and l[j]<=tp):
                    fill=max(tp,o[j]) if d==1 else min(tp,o[j])
                    q=min(fr_,left); bank+=q*(fill-e)*d/R; left-=q; done[k]=True
            if be_at is not None and ((d==1 and h[j]>=e+be_at*R) or (d==-1 and l[j]<=e-be_at*R)):
                sl=max(sl,e) if d==1 else min(sl,e)
            path[day[j]]=bank+left*(c[j]-e)*d/R
            if left<=1e-9: px=e; why='tp'; j=j; break
            if j+1<n and ex[j]==-d:
                px=o[j+1];why='x';j=j+1;break
            j+=1
        if px is None: break
        days=(idx[j]-idx[j0]).total_seconds()/86400
        gross=bank+left*(px-e)*d/R; cost=cf(e)/R; finc=fr*e*days/365/R
        out.append(dict(t=idx[j0],tx=idx[j],d=d,e=e,rp=R/e,nu=1,R=gross-cost-finc,why=why,days=days,path=path,tag=tag))
        i=j if why in('sl','tp') else j-1
    return out
P={'xau':(180,3,3),'btc':(240,2,2)}
V={'giữ cả lệnh (hiện tại)':([],None),
   '1/2 ở TP1, còn lại giữ, SL về giá vào':([(1,.5)],1),
   '1/2 ở TP1, còn lại giữ, SL giữ nguyên':([(1,.5)],None),
   '1/3 TP1, 1/3 TP2, còn lại giữ, SL về giá vào':([(1,1/3),(2,1/3)],1),
   '1/3 TP1, 1/3 TP2, 1/3 TP3 (đóng hết ở TP3)':([(1,1/3),(2,1/3),(3,1/3)],1),
   '1/2 ở TP2, còn lại giữ, SL về giá vào ở TP1':([(2,.5)],1),
   'chốt hết ở TP1':([(1,1)],None),
   'chốt hết ở TP2':([(2,1)],None),
   'không chốt, SL về giá vào khi chạm TP1':([],1)}
def sigs(a,D):
    m=load(a,'m15'); m=m[m.index>=('2018-06-01' if a=='btc' else '2020-01-01')]
    Rm,F,sl=P[a]
    if D==45:
        df=rs(m,45); hr=rs(m,Rm); fR=htf(df,hr,supertrend(hr,10,3)).values
        fl=np.sign(supertrend(df,10,F).diff().fillna(0)).values.astype(int); sig=np.where(fR==fl,fl,0)
    else:
        df=m; h1=rs(m,60); h4=rs(m,240)
        f1=htf(df,h1,supertrend(h1,10,3)).values; f4=htf(df,h4,supertrend(h4,10,3)).values
        fl=np.sign(supertrend(df,10,F).diff().fillna(0)).values.astype(int); sig=np.where((fl==f1)&(fl==f4),fl,0)
    return df,sig.astype(int),fl,sl
res={}
for D in [45,15]:
    S={a:sigs(a,D) for a in ['xau','btc']}
    print(f'===== khung {D}\'',flush=True)
    for vn,(parts,be) in V.items():
        tr={a:run_split(S[a][0],a,S[a][1],S[a][2],S[a][3],parts,be,tag=('vàng ' if a=='xau' else 'BTC ')+str(D)) for a in S}
        res[(D,vn)]=tr
        both=tr['xau']+tr['btc']; t=pd.DataFrame(both)
        r=s16.sim(both,0.01,start='2020-01-01',end='2026-11-12',maxpos=12)
        rx=s16.sim(tr['xau'],0.01,start='2020-01-01',end='2026-11-12',maxpos=12); rb=s16.sim(tr['btc'],0.01,start='2020-01-01',end='2026-11-12',maxpos=12)
        print(f'{vn:48s} thắng {100*(t.R>0).mean():3.0f}% R/lệnh {t.R.mean():+.3f} | TK vàng+BTC {100*r["cagr"]:6.1f}%/năm sụt {100*r["dd"]:5.1f}% | vàng {100*rx["cagr"]:5.1f}%/{100*rx["dd"]:4.1f}% | BTC {100*rb["cagr"]:5.1f}%/{100*rb["dd"]:4.1f}%',flush=True)
pickle.dump(res,open('s34.pkl','wb'))
