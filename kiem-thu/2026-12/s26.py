# s26: lướt 45' — so khung quy chiếu 1h, 2h, 3h, 4h (vàng + BTC), chọn tham số tốt nhất từng quy chiếu + mô phỏng tài khoản
import lib2; lib2.REVX[0]=True
import lib2 as L
from eng import *
from s1 import supertrend
from s24 import rs
import s16, multiprocessing as mp
def job(args):
    a,Rm=args
    m=load(a,'m15')
    if a=='btc': m=m[m.index>='2018-06-01']
    df=rs(m,45); hr=rs(m,Rm); fR=htf(df,hr,supertrend(hr,10,3)).values
    rows=[]
    for F in [2,2.5,3,4]:
        fl=np.sign(supertrend(df,10,F).diff().fillna(0)).values.astype(int)
        for sl in [2,3]:
            tr=run(df,a,np.where(fR==fl,fl,0).astype(int),fl,stop_atr=sl,tag=('vàng' if a=='xau' else 'BTC')+' 45')
            A=summ(tr,b='2024-01-01');B=summ(tr,a='2024-01-01')
            rows.append(dict(a=a,Rm=Rm,F=F,sl=sl,IS=A['Spy'],OOS=B['Spy'],DDi=A['DD'],DDo=B['DD'],n=B['n']/2.9,tr=tr))
    return rows
if __name__=='__main__':
    with mp.Pool(4) as p: out=p.map(job,[(a,R) for a in ['xau','btc'] for R in [60,120,180,240]])
    rows=[r for o in out for r in o]; d=pd.DataFrame(rows); d['minS']=d[['IS','OOS']].min(axis=1)
    for a in ['xau','btc']:
        print('=====',a)
        for Rm,g in d[d.a==a].groupby('Rm'):
            b=g.sort_values('minS',ascending=False).iloc[0]
            print(f'  QC {Rm//60}h: tốt nhất F{b.F} SL{b.sl} R/năm {b.IS:+.1f}/{b.OOS:+.1f} sụt {b.DDi:.0f}/{b.DDo:.0f}R lệnh/năm {b.n:.0f} | {100*(g.minS>0).mean():.0f}% bộ tham số có lời, trung vị {g.minS.median():+.1f}')
    print('===== TÀI KHOẢN vàng+BTC 1%, tối đa 12 lệnh, 2020–11/2026')
    for Rm in [60,120,180,240]:
        tr=[]
        for a in ['xau','btc']:
            g=d[(d.a==a)&(d.Rm==Rm)].sort_values('minS',ascending=False).iloc[0]; tr+=g.tr
        r=s16.sim(tr,0.01,maxpos=12); r1=s16.sim(tr,0.01,end='2024-01-01',maxpos=12); r2=s16.sim(tr,0.01,start='2024-01-01',maxpos=12)
        print(f'  QC {Rm//60}h: {100*r["cagr"]:.1f}%/năm, sụt {100*r["dd"]:.1f}%, năm tệ {100*r["worst_year"]:.1f}% | 2020–23 {100*r1["cagr"]:.1f}% sụt {100*r1["dd"]:.0f}% | 2024–26 {100*r2["cagr"]:.1f}% sụt {100*r2["dd"]:.0f}%',flush=True)
