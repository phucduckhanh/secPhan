# s33: lệnh 15' (chế độ 15' của v3: lọc Supertrend 1h + 4h) xuất hiện khi 45' KHÔNG có lệnh: lời hay lỗ?
from eng import *
from s1 import supertrend
from s24 import rs
import pickle
R32=pickle.load(open('s32.pkl','rb'))
P={'xau':(3,3),'btc':(2,2)}
rows=[]
for a in ['xau','btc']:
    F,sl=P[a]
    m=load(a,'m15'); m=m[m.index>=('2018-06-01' if a=='btc' else '2020-01-01')]
    h1=rs(m,60); h4=rs(m,240)
    f1=htf(m,h1,supertrend(h1,10,3)).values; f4=htf(m,h4,supertrend(h4,10,3)).values
    fl=np.sign(supertrend(m,10,F).diff().fillna(0)).values.astype(int)
    sig=np.where((fl==f1)&(fl==f4),fl,0).astype(int)
    t15=pd.DataFrame(run(m,a,sig,fl,stop_atr=sl,tag=a))
    t45=pd.DataFrame(R32[a]['45'])
    inside=np.zeros(len(t15),bool)
    for _,r in t45.iterrows(): inside|=((t15.t>=r.t)&(t15.t<r.tx)).values
    t15['in45']=inside
    for per,a0,b0 in [('2020–26','2020-01-01','2026-12-31'),('6 tháng gần nhất','2026-05-15','2026-12-31')]:
        x=t15[(t15.t>=a0)&(t15.t<b0)]; y45=t45[(t45.t>=a0)&(t45.t<b0)]
        yrs=max(0.5,(pd.Timestamp(b0 if b0<'2026-12' else ('2026-11-11' if a=='xau' else '2026-12-09'),tz='UTC')-pd.Timestamp(a0,tz='UTC')).days/365.25)
        for lab,z in [('45 (v3)',y45),('15 tất cả',x),('15 lúc 45 KHÔNG có lệnh',x[~x.in45]),('15 lúc 45 đang có lệnh',x[x.in45])]:
            rows.append(dict(mã=a,kỳ=per,loại=lab,lệnh_năm=round(len(z)/yrs),thắng=round(100*(z.R>0).mean()),R_lệnh=round(z.R.mean(),3),R_năm=round(z.R.sum()/yrs,1),lời_lớn_nhất=round(z.R.max(),1),thua_liền=int((z.R<=0).astype(int).groupby((z.R>0).cumsum()).sum().max())))
d=pd.DataFrame(rows); pd.set_option('display.width',200); print(d.to_string(index=False))
