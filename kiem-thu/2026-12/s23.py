# s23: lướt 15' lọc theo Supertrend 1h, 45', 1h+45' (so với 1h+4h)
from eng import *
from s1 import supertrend
from s20 import r45
import pickle, s16
def mk(a,F,fn,sl):
    m=load(a,'m15')
    if a=='btc': m=m[m.index>='2018-06-01']
    h1=load(a,'h1');h4=load(a,'h4');m45=r45(m)
    fl=np.sign(supertrend(m,10,F).diff().fillna(0)).values.astype(int)
    f1=htf(m,h1,supertrend(h1,10,3)).values; f4=htf(m,h4,supertrend(h4,10,3)).values; f45=htf(m,m45,supertrend(m45,10,3)).values
    fv={'1h':f1,"45'":f45,"1h+45'":np.where(f1==f45,f1,0),'1h+4h':np.where(f1==f4,f1,0)}[fn]
    return run(m,a,np.where(fv==fl,fl,0).astype(int),fl,stop_atr=sl,tag=('vàng' if a=='xau' else 'BTC')+' 15')
def rs(tr):
    o=[]
    for kw in [dict(b='2024-01-01'),dict(a='2024-01-01')]:
        s=summ(tr,**kw); o.append(f'n/năm={s["n"]/(4 if a=="xau" else 5.6) if "b" in kw else s["n"]/2.9:4.0f} E={s["E"]:+.2f} R/năm={s["Spy"]:+6.1f} DD={s["DD"]:5.1f}')
    return ' | '.join(o)
for fn in ['1h',"45'","1h+45'",'1h+4h']:
    print('===== lọc',fn)
    allt=[]
    for a in ['xau','btc']:
        best=None
        for F in [2.5,3,4]:
            for sl in [2,3]:
                tr=mk(a,F,fn,sl); s=summ(tr,b='2024-01-01'); s2=summ(tr,a='2024-01-01')
                print(f'  {a} F{F} SL{sl}: {rs(tr)}',flush=True)
                if fn=='1h+4h': pass
                sc=min(s['Spy'],s2['Spy'])
                if best is None or sc>best[0]: best=(sc,F,sl,tr)
        print(f'  -> {a} chọn F{best[1]} SL{best[2]}'); allt+=best[3]
    r=s16.sim(allt,0.01,maxpos=12)
    print(f'  TÀI KHOẢN vàng+BTC 1%: CAGR={100*r["cagr"]:.1f}% DD={100*r["dd"]:.1f}% năm tệ={100*r["worst_year"]:.1f}%',flush=True)
