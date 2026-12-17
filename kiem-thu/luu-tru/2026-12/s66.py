# s66: nhịp mạnh bị bỏ lỡ và các cách vào bổ sung (mô phỏng trên nến 45' mốc UTC, vào giá mở nến sau, SL có gap)
import os,sys; sys.path.insert(0,'.')
import numpy as np, pandas as pd
exec(open('s62.py').read().split('for a,F,sl,ref in')[0])
FEE={'btc':0.06,'eth':0.06,'xau':0.012}; SWAP={'btc':0.18,'eth':0.18,'xau':0.04}
P=[(1577836800,1704067200),(1704067200,1767225600),(1767225600,1794528000)]
def prep(a,F,ref):
    m=m15(a); m=m[m.index>='2019-10-01']; b=build(m,45)
    D=-st_mql(b,F)                       # 1 tăng, -1 giảm
    A=atr_rma(b.high.values,b.low.values,b.close.values,14)
    if ref:
        rb=build(m,ref); rd=-st_mql(rb,3.0); keys=b.index.values-b.index.values%(ref*60)
        R=pd.Series(rd,rb.index).shift(1).reindex(keys).fillna(0).values.astype(int)
    else: R=None
    return b,D,A,R
def run(a,b,D,A,R,sl,mode=set(),N=20,swap=True):
    o,h,l,c=[b[k].values for k in ('open','high','low','close')]; t=b.index.values; n=len(c)
    hiN=pd.Series(h).shift(1).rolling(N).max().values; loN=pd.Series(l).shift(1).rolling(N).min().values
    ok=lambda i,d: True if R is None else R[i]==d
    p=0; e=s=rk=0.0; ti=0; out=[]; pos=np.zeros(n,int); why=np.zeros(n,int)   # why: 1 vừa SL, 2 bị lọc QC
    flat_reason=0
    for i in range(30,n-1):
        # trong nến i: kiểm SL
        if p!=0 and i>ti:
            if (p==1 and l[i]<=s) or (p==-1 and h[i]>=s):
                px=o[i] if ((p==1 and o[i]<s) or (p==-1 and o[i]>s)) else s
                out.append((t[ti],p,(px-e)*p/rk,e/rk,(t[i]-t[ti])/86400)); p=0; flat_reason=1
        flip=D[i]!=D[i-1]; d=D[i]; act=None
        if p!=0 and flip and d!=p:
            px=o[i+1]; out.append((t[ti],p,(px-e)*p/rk,e/rk,(t[i+1]-t[ti])/86400)); p=0; flat_reason=0
        if p==0 and not np.isnan(A[i]):
            if flip:
                if ok(i,d): act='base'
                else: flat_reason=2
            elif 'reSL' in mode and flat_reason==1 and ok(i,d) and ((d==1 and c[i]>hiN[i]) or (d==-1 and c[i]<loN[i])): act='reSL'
            elif 'lateQC' in mode and flat_reason==2 and R is not None and R[i]==d and R[i-1]!=d: act='lateQC'
            elif 'reQC' in mode and flat_reason==2 and ok(i,d) and ((d==1 and c[i]>hiN[i]) or (d==-1 and c[i]<loN[i])): act='reQC'
            elif 'bo' in mode and ok(i,d) and ((d==1 and c[i]>hiN[i]) or (d==-1 and c[i]<loN[i])): act='bo'
        if act:
            e=o[i+1]; s=c[i]-d*sl*A[i]; rk=(e-s)*d
            if rk>0.3*sl*A[i]: p=d; ti=i+1; flat_reason=0
        pos[i]=p; why[i]=flat_reason if p==0 else 0
    T=pd.DataFrame(out,columns=['t','d','g','lev','days'])
    T['R']=T.g-FEE[a]/100*T.lev-(SWAP[a]*T.days/365*T.lev if swap else 0)
    return T,pos,why
def big(b,A,H=16,K=3.0):
    c=b.close.values; f=pd.Series(c).shift(-H).values-c
    return np.where(f>=K*A,1,np.where(f<=-K*A,-1,0))
def rep(T):
    r=[T[(T.t>=s)&(T.t<e)].R.sum() for s,e in P]; cs=T.R.cumsum(); dd=(cs.cummax().clip(lower=0)-cs).max()
    return r,T.R.sum(),dd,len(T)
CFG={'btc':(2,2,240),'eth':(2,2,None),'xau':(3,3,180)}
VAR=[('Hiện tại',set()),('+ Vào lại sau SL khi phá đỉnh/đáy 20 nến',{'reSL'}),('+ Vào muộn khi QC quay cùng chiều',{'lateQC'}),
     ('+ Vào lại lệnh bị lọc QC khi phá đỉnh/đáy 20 nến',{'reQC'}),('+ Vào lại sau SL + lệnh bị lọc (phá 20 nến)',{'reSL','reQC'}),
     ('+ Phá đỉnh/đáy 20 nến bất kỳ lúc nào đang đứng ngoài',{'bo'})]
tot={}
for a,(F,sl,ref) in CFG.items():
    b,D,A,R=prep(a,F,ref); B=big(b,A); tt=b.index.values; inr=(tt>=1577836800)&(tt<1794528000)
    for name,md in VAR:
        T,pos,why=run(a,b,D,A,R,sl,md); r,s,dd,nt=rep(T)
        bm=(B!=0)&inr; cov=(pos[bm]==B[bm]).mean()*100; wrong=(pos[bm]==-B[bm]).mean()*100
        fl=(pos[bm]==0); lsl=(fl&(why[bm]==1)).mean()*100; lqc=(fl&(why[bm]==2)).mean()*100
        tot.setdefault(name,[0,0,0,0,0]); x=tot[name]; x[0]+=r[0];x[1]+=r[1];x[2]+=r[2];x[3]+=s;x[4]+=nt
        print(f'{a}\t{name}\t{nt} lệnh\t'+'/'.join(f'{v:+.0f}' for v in r)+f'\t{s:+.0f}R\tsụt {dd:.0f}R\tbắt đúng {cov:.0f}%\tngược {wrong:.0f}%\tlỡ sau SL {lsl:.0f}%\tlỡ do QC {lqc:.0f}%',flush=True)
print('TỔNG 3 mã (2020–23/2024–25/2026, sau phí + swap giả định)')
for k,x in tot.items(): print(f'{k}\t{x[4]} lệnh\t{x[0]:+.0f}/{x[1]:+.0f}/{x[2]:+.0f}\t{x[3]:+.0f}R')
