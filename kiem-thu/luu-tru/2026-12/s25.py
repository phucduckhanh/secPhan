# s25: mô phỏng tài khoản cho cấu hình tốt nhất từng khung lướt (s24)
from eng import *
from s1 import supertrend
from s24 import rs
import pickle, s16
def mk(a,D,Rm,F,sl,tag):
    m=load(a,'m15')
    if a=='btc': m=m[m.index>='2018-06-01']
    df=rs(m,D); hr=rs(m,Rm)
    fl=np.sign(supertrend(df,10,F).diff().fillna(0)).values.astype(int)
    fR=htf(df,hr,supertrend(hr,10,3)).values
    return run(df,a,np.where(fR==fl,fl,0).astype(int),fl,stop_atr=sl,tag=tag)
CF={"15' (vàng QC 90', BTC QC 1h)":[('xau',15,90,4,2),('btc',15,60,4,2)],
    "30' (vàng QC 3h, BTC QC 1h)":[('xau',30,180,4,3),('btc',30,60,2.5,3)],
    "45' quy chiếu 3h":[('xau',45,180,3,3),('btc',45,180,2,2)],
    "1h quy chiếu 3h/4h":[('xau',60,180,2.5,2),('btc',60,240,2,3)]}
res=pickle.load(open('s15.pkl','rb')); out={}
def pr(lab,r): print(f'  {lab:30s} CAGR={100*r["cagr"]:6.1f}% DD={100*r["dd"]:5.1f}% năm tệ={100*r["worst_year"]:6.1f}%',flush=True)
for name,cs in CF.items():
    tr=[]
    for a,D,Rm,F,sl in cs: tr+=mk(a,D,Rm,F,sl,('vàng ' if a=='xau' else 'BTC ')+str(D))
    out[name]=tr; print('=====',name)
    for a_,b_ in [('2020-01-01','2026-11-12'),('2020-01-01','2024-01-01'),('2024-01-01','2026-11-12')]:
        pr(f'vàng+BTC 1% {a_[:4]}–{b_[:4]}',s16.sim(tr,0.01,start=a_,end=b_,maxpos=12))
    pr('+17 CP ngày 1% 2020–2026',s16.sim(tr+res[('CP','gốc')],0.01,maxpos=12))
pickle.dump(out,open('s25.pkl','wb'))
