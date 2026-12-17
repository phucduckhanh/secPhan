# s71: thống kê kiểm chứng v3.3 (45' chuẩn, mốc UTC, sau phí + swap), theo năm, + kiểm độ bền
exec(open('/home/user/scratch/s66.py').read().split("CFG={")[0])
CFG={'btc':(2,2,240),'eth':(2,2,None),'xau':(3,3,180)}
import json; res={}
for a,(F,sl,ref) in CFG.items():
    b,D,A,R=prep(a,F,ref); T,_,_=run(a,b,D,A,R,sl); T=T[(T.t>=1577836800)&(T.t<1794528000)].copy()
    T['y']=pd.to_datetime(T.t,unit='s').dt.year
    rows=[]
    for y,g in T.groupby('y'):
        cs=g.R.cumsum(); dd=(cs.cummax().clip(lower=0)-cs).max()
        rows.append(dict(y=int(y),n=len(g),win=round((g.R>0).mean()*100),sumR=round(g.R.sum(),1),avg=round(g.R.mean(),3),best=round(g.R.max(),1),worst=round(g.R.min(),1),dd=round(dd,1),hold=round(g.days.mean()*24,1)))
    cs=T.R.cumsum(); dd=(cs.cummax().clip(lower=0)-cs).max()
    # chuỗi thua dài nhất
    l=m=0
    for r in T.R:
        l=l+1 if r<=0 else 0; m=max(m,l)
    gw=T.R[T.R>0].sum(); gl=-T.R[T.R<=0].sum()
    fee2=(T.R-FEE[a]/100*T.lev).sum(); noswap=(T.R+SWAP[a]*T.days/365*T.lev).sum()
    big=T.R.nlargest(int(len(T)*0.05)).sum()
    res[a]=dict(rows=rows,tot=dict(n=len(T),win=round((T.R>0).mean()*100),sumR=round(T.R.sum(),1),avg=round(T.R.mean(),3),dd=round(dd,1),pf=round(gw/gl,2),streak=m,fee2=round(fee2,1),noswap=round(noswap,1),top5=round(big,1),yrs_pos=sum(r['sumR']>0 for r in rows),yrs=len(rows)))
    print(a,json.dumps(res[a]["tot"],ensure_ascii=False,default=float)); [print(' ',r) for r in rows]
json.dump(res,open("s71.json","w"),ensure_ascii=False,default=float)
