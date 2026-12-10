# s27: tín hiệu 45' (vàng QC 3h F3 SL3; BTC QC 4h F2 SL2), canh giá vào bằng nến 15'
from eng import *
from s1 import supertrend
from s24 import rs
import s16, multiprocessing as mp
CF={'xau':(180,3,3),'btc':(240,2,2)}
def prep(a):
    m=load(a,'m15')
    if a=='btc': m=m[m.index>='2018-06-01']
    Rm,F,sl=CF[a]; d45=rs(m,45); hr=rs(m,Rm)
    fl=np.sign(supertrend(d45,10,F).diff().fillna(0)).values.astype(int)
    fR=htf(d45,hr,supertrend(hr,10,3)).values
    sig=np.where(fR==fl,fl,0).astype(int); A=atr(d45).values
    close_t=d45.index+pd.Timedelta(minutes=45)      # thời điểm đóng nến 45'
    # ánh xạ sang m15: vị trí nến 15' cuối cùng của mỗi nến 45'
    pos=np.searchsorted(m.index.values,close_t.values)-1
    st15=supertrend(m,10,2).values
    return m,d45,sig,fl,A,pos,sl,st15
def run27(a,mode,k=0.5,W=6):
    m,d45,sig,fl,A,pos,slx,st15=prep(a)
    o=m.open.values;h=m.high.values;l=m.low.values;c=m.close.values;idx=m.index;n=len(c)
    exit15=np.zeros(n,int)
    for i in range(len(fl)):
        if fl[i]!=0 and 0<=pos[i]<n: exit15[pos[i]]=fl[i]
    cf=COSTF[a]; fr=FIN[a]; out=[]; busy_until=-1
    for i in range(len(sig)):
        d=sig[i]; p=pos[i]
        if d==0 or p<0 or p>=n-2 or p<=busy_until or not np.isfinite(A[i]): continue
        sc=d45.close.values[i]; SL=sc-d*slx*A[i]
        e=None;j0=None
        if mode=='ngay': j0=p+1; e=o[j0]
        elif mode=='hoi':        # lệnh chờ giá hồi k*ATR, hiệu lực W nến 15'
            lp=sc-d*k*A[i]
            for j in range(p+1,min(n,p+1+W)):
                if exit15[j-1]==-d: break
                if (d==1 and l[j]<=lp) or (d==-1 and h[j]>=lp): e=min(o[j],lp) if d==1 else max(o[j],lp); j0=j; break
        elif mode=='hoi_or_mkt': # hồi thì khớp, hết hạn thì vào giá thị trường
            lp=sc-d*k*A[i]
            for j in range(p+1,min(n,p+1+W)):
                if (d==1 and l[j]<=lp) or (d==-1 and h[j]>=lp): e=min(o[j],lp) if d==1 else max(o[j],lp); j0=j; break
            if e is None and p+W+1<n: j0=p+W+1; e=o[j0]
        elif mode=='st15':       # chờ Supertrend 15' quay về cùng chiều sau khi hồi (lật ngược rồi lật lại)
            seen=False
            for j in range(p+1,min(n-1,p+1+W)):
                if st15[j]==-d: seen=True
                elif seen and st15[j]==d: j0=j+1; e=o[j0]; break
        if e is None: continue
        if (e-SL)*d<=0: continue
        R=(e-SL)*d; j=j0; px=None
        while j<n:
            if (d==1 and l[j]<=SL) or (d==-1 and h[j]>=SL):
                px=SL if not ((d==1 and o[j]<SL) or (d==-1 and o[j]>SL)) else o[j]; break
            if j+1<n and exit15[j]==-d: px=o[j+1]; j+=1; break
            j+=1
        if px is None: break
        days=(idx[j]-idx[j0]).total_seconds()/86400
        r=(px-e)*d/R-cf(e)/R-fr*e*days/365/R
        out.append(dict(t=idx[j0],tx=idx[j],d=d,e=e,rp=R/e,nu=1,R=r,fin=0,path={},tag=('vàng' if a=='xau' else 'BTC')+' 45'))
        busy_until=j
    return out
def rep(a,lab,tr):
    A=summ(tr,b='2024-01-01');B=summ(tr,a='2024-01-01')
    print(f'  {a} {lab:34s} IS n={A["n"]:4d} E={A["E"]:+.2f} R/năm={A["Spy"]:+6.1f} DD={A["DD"]:5.1f} | OOS n={B["n"]:4d} E={B["E"]:+.2f} R/năm={B["Spy"]:+6.1f} DD={B["DD"]:5.1f}',flush=True)
def job(args):
    a,lab,mode,kw=args; return (a,lab,run27(a,mode,**kw))
if __name__=='__main__':
    V=[('vào ngay (gốc)','ngay',{}),('chờ hồi 0,25 ATR, tối đa 3 nến 15\'','hoi',dict(k=0.25,W=3)),('chờ hồi 0,5 ATR, tối đa 3 nến','hoi',dict(k=0.5,W=3)),
       ('chờ hồi 0,5 ATR, tối đa 6 nến','hoi',dict(k=0.5,W=6)),('chờ hồi 1 ATR, tối đa 6 nến','hoi',dict(k=1.0,W=6)),
       ('hồi 0,5 ATR hoặc vào sau 3 nến','hoi_or_mkt',dict(k=0.5,W=3)),('Supertrend 15\' lật lại cùng chiều (≤6 nến)','st15',dict(W=6))]
    jobs=[(a,lab,mode,kw) for a in ['xau','btc'] for lab,mode,kw in V]
    with mp.Pool(4) as p: res=p.map(job,jobs)
    R={}
    for a,lab,tr in res: rep(a,lab,tr); R[(a,lab)]=tr
    print('== tài khoản vàng+BTC 1%, tối đa 12 lệnh (không tính lãi/lỗ mở theo ngày)')
    for lab,_,_ in V:
        r=s16.sim(R[('xau',lab)]+R[('btc',lab)],0.01,maxpos=12)
        print(f'  {lab:40s} {100*r["cagr"]:6.1f}%/năm sụt {100*r["dd"]:5.1f}%',flush=True)
