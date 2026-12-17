# s22: mô phỏng tài khoản ký quỹ cho chế độ 15', 45', 1 giờ (vàng + BTC, + 17 CP nến ngày), 1%/lệnh, tối đa 12 lệnh
from eng import *
from s1 import supertrend
from s20 import r45
import pickle
import s16
res=pickle.load(open('s15.pkl','rb'))
def trades(a,tf,F,fn,sl,tag):
    m=load(a,'m15')
    if a=='btc': m=m[m.index>='2018-06-01']
    df=m if tf=='15' else r45(m)
    h1=load(a,'h1');h4=load(a,'h4')
    fl=np.sign(supertrend(df,10,F).diff().fillna(0)).values.astype(int)
    f1=htf(df,h1,supertrend(h1,10,3)).values; f4=htf(df,h4,supertrend(h4,10,3)).values
    fv={'1h':f1,'4h':f4,'1h+4h':np.where(f1==f4,f1,0)}[fn]
    sig=np.where(fv==fl,fl,0).astype(int)
    return run(df,a,sig,fl,stop_atr=sl,tag=tag)
T={}
T['15']=trades('xau','15',2.5,'1h+4h',3,'vàng 15')+trades('btc','15',4,'1h+4h',2,'BTC 15')
T['45']=trades('xau','45',2,'1h',3,'vàng 45')+trades('btc','45',2,'4h',2,'BTC 45')
T['60']=res[('vàng 1h','gốc')]+res[('BTC 1h','gốc')]
pickle.dump(T,open('s22.pkl','wb'))
def pr(lab,r): print(f'  {lab:44s} 1000$→{r["end"]:>11,.0f}$ CAGR={100*r["cagr"]:6.1f}% DD={100*r["dd"]:5.1f}% năm tệ={100*r["worst_year"]:6.1f}%',flush=True)
for k,lab in [('15',"Lướt 15'"),('45',"Lướt 45'"),('60','Xu hướng 1 giờ')]:
    print('=====',lab)
    for f in [0.005,0.01]:
        pr(f'vàng + BTC, {100*f}%',s16.sim(T[k],f,maxpos=12))
        pr(f'vàng + BTC + 17 CP ngày, {100*f}%',s16.sim(T[k]+res[('CP','gốc')],f,maxpos=12))
    for a,b in [('2020-01-01','2024-01-01'),('2024-01-01','2026-11-12')]:
        pr(f'vàng + BTC 1%, {a[:4]}–{b[:4]}',s16.sim(T[k],0.01,start=a,end=b,maxpos=12))
