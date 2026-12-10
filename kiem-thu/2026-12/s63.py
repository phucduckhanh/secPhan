# s63: tín hiệu v3.2 khung 45' (mốc UTC như robot), canh điểm vào bằng nến 15'. Cộng R sau phí, 2020–11/2026.
# SL giữ đúng mức giá của tín hiệu (giá đóng 45' ∓ SL×ATR45); R tính theo khoảng giá vào thực tế → SL (rủi ro tiền mỗi lệnh như nhau).
import numpy as np, pandas as pd, sys
exec(open('s62.py').read().split('for a,F,sl,ref')[0])
FEE={'btc':0.06,'eth':0.06,'xau':0.012}
def sigs(a,F,sl,ref):
    m=m15(a); m=m[m.index>='2019-10-01']; b=build(m,45); d=st_mql(b,F)
    fu=np.r_[False,(d[1:]<0)&(d[:-1]>0)]; fd=np.r_[False,(d[1:]>0)&(d[:-1]<0)]
    fl=np.where(fu,1,np.where(fd,-1,0))
    if ref:
        rb=build(m,ref); rd=st_mql(rb,3.0); keys=b.index.values-b.index.values%(ref*60)
        prev=pd.Series(rd,rb.index).shift(1).reindex(keys).values
        ok=np.where(fl==1,prev==-1,np.where(fl==-1,prev==1,False)); sig=np.where(ok,fl,0)
    else: sig=fl
    A=atr_rma(b.high.values,b.low.values,b.close.values,14)
    return m,b,sig,fl,A
def st15(m,F):
    ix=m.index.tz_convert(None); bb=pd.DataFrame({'open':m.open.values,'high':m.high.values,'low':m.low.values,'close':m.close.values})
    return st_mql(bb,F)
def sim(a,m,b,sig,fl,A,sl,mode,k=0.0,N=0,fallback='skip',d15=None):
    u=((m.index.tz_convert(None)-pd.Timestamp('1970-01-01'))//pd.Timedelta(seconds=1)).values
    o,h,l,c=m.open.values,m.high.values,m.low.values,m.close.values
    bt=b.index.values; end=bt+45*60
    pos=np.searchsorted(u,end)            # chỉ số nến 15' đầu tiên sau khi nến 45' đóng
    flips=np.where(fl!=0)[0]
    out=[]; busy_until=-1
    for i in np.where(sig!=0)[0]:
        if bt[i]<1577836800 or bt[i]>=1794528000: continue   # 2020-01-01 .. 2026-11-13
        d=sig[i]; j0=pos[i]
        if j0>=len(o) or j0<=busy_until or not np.isfinite(A[i]): continue
        slp=c_close=b.close.values[i]; slp=b.close.values[i]-d*sl*A[i]
        # nến 45' đổi chiều kế tiếp (thoát)
        nf=flips[flips>i]; nf=[x for x in nf if fl[x]==-d]; jx=pos[nf[0]] if nf else len(o)-1
        # tìm giá vào
        e=None; je=None
        if mode=='mkt': e,je=o[j0],j0
        elif mode=='limit':
            lim=b.close.values[i]-d*k*A[i]
            for j in range(j0,min(j0+N,jx)):
                if (d==1 and o[j]<=lim) or (d==-1 and o[j]>=lim): e,je=o[j],j; break
                if (d==1 and l[j]<=lim) or (d==-1 and h[j]>=lim): e,je=lim,j; break
            if e is None and fallback=='mkt' and j0+N<jx: e,je=o[j0+N],j0+N
        elif mode=='st15':   # chờ Supertrend 15' cùng chiều sau khi có nhịp ngược (hoặc đang cùng chiều thì vào ngay nếu k==0)
            seen_against = k>0 and False
            for j in range(j0,min(j0+N,jx)):
                cur=-d15[j-1]   # hướng 15' của nến đã đóng trước j: d15=-1 tăng
                if cur==-d: seen_against=True
                if cur==d and (seen_against or k==0): e,je=o[j],j; break
            if e is None and fallback=='mkt' and j0+N<jx: e,je=o[j0+N],j0+N
        if e is None: continue
        R=(e-slp)*d
        if R<=0.3*sl*A[i]: continue        # giá đã sát/qua SL, bỏ
        px=None
        for j in range(je,jx):
            if (d==1 and l[j]<=slp) or (d==-1 and h[j]>=slp):
                px=slp if not ((d==1 and o[j]<slp) or (d==-1 and o[j]>slp)) else o[j]
                if j==je and mode=='limit' and e==b.close.values[i]-d*k*A[i]: px=slp
                break
        if px is None: px=o[jx]; j=jx
        g=(px-e)*d/R - FEE[a]/100*e/R
        out.append((bt[i],g)); busy_until=j
    t=pd.DataFrame(out,columns=['t','R']); c=t.R.cumsum(); dd=(c.cummax().clip(lower=0)-c).max()
    return t.R.sum(),len(t),dd,(t.R>0).mean()*100
for a,F,sl,ref in [('btc',2,2,240),('eth',2,2,None),('xau',3,3,180)]:
    m,b,sig,fl,A=sigs(a,F,sl,ref); d15=st15(m,F)
    V=[('Vào ngay (hiện tại)','mkt',0,0,'skip'),
       ('Chờ hồi 0,25 ATR trong 3 nến 15\', không có thì bỏ','limit',0.25,3,'skip'),
       ('Chờ hồi 0,25 ATR trong 3 nến 15\', không có thì vào giá thị trường','limit',0.25,3,'mkt'),
       ('Chờ hồi 0,5 ATR trong 6 nến 15\', không có thì bỏ','limit',0.5,6,'skip'),
       ('Chờ hồi 0,5 ATR trong 6 nến 15\', không có thì vào thị trường','limit',0.5,6,'mkt'),
       ('Chờ hồi 1 ATR trong 12 nến 15\', không có thì bỏ','limit',1.0,12,'skip'),
       ('Supertrend 15\' cùng chiều thì vào (chờ tối đa 6 nến)','st15',0,6,'skip'),
       ('Supertrend 15\' ngược rồi quay lại cùng chiều (tối đa 12 nến), không có thì bỏ','st15',1,12,'skip'),
       ('Supertrend 15\' ngược rồi quay lại (tối đa 12 nến), không có thì vào thị trường','st15',1,12,'mkt')]
    for name,mode,k,N,fb in V:
        r=sim(a,m,b,sig,fl,A,sl,mode,k,N,fb,d15)
        print(f'{a}\t{name}\t{r[0]:+.0f}R\t{r[1]} lệnh\tsụt {r[2]:.0f}R\tthắng {r[3]:.0f}%',flush=True)
