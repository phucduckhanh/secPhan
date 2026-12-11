# s70: lệnh mẹ 45' quyết định hướng và THOÁT; khung nhỏ (15'/5') chỉ chọn điểm vào. Cộng R sau phí + swap.
exec(open('/home/user/scratch/s69.py').read().split("a=sys.argv[1]")[0])
def parent(a,b,D,A,R,sl):
    o,h,l,c=[b[k].values for k in ('open','high','low','close')]; t=b.index.values; n=len(c); p=0; out=[]
    for i in range(30,n-1):
        if p!=0 and i>ti and ((p==1 and l[i]<=s) or (p==-1 and h[i]>=s)):
            px=o[i] if ((p==1 and o[i]<s) or (p==-1 and o[i]>s)) else s
            out.append((t[ti],t[i],px,s,p,c[ti-1],A[ti-1])); p=0
        d=D[i]; flip=D[i]!=D[i-1]
        if p!=0 and flip and d!=p: out.append((t[ti],t[i+1],o[i+1],s,p,c[ti-1],A[ti-1])); p=0
        if p==0 and flip and not np.isnan(A[i]) and (R is None or R[i]==d):
            e=o[i+1]; s=c[i]-d*sl*A[i]
            if (e-s)*d>0.3*sl*A[i]: p=d; ti=i+1
    return out
def R_of(a,e,x,s,d,t0,t1):
    rk=(e-s)*d; return (x-e)*d/rk-FEE[a]/100*e/rk-SWAP[a]*(t1-t0)/86400/365*e/rk
def test(a,Tp,bs,Fc,mode,win,K,slA):
    o=bs.open.values; t=bs.index.values; D=-st_mql(bs,Fc); fl=np.r_[False,D[1:]!=D[:-1]]
    rows=[]
    for (t0,t1,x,s,d,c0,a0) in Tp:
        if t0<1577836800: continue
        i0=np.searchsorted(t,t0); i1=np.searchsorted(t,t1)   # vào được ở nến nhỏ có mở < t1
        ent=[]
        if mode=='me+con': ent.append(i0)
        for j in range(i0,i1-1):
            if fl[j] and D[j]==d and j+1<i1:
                if mode=='cho' and ent: break
                if (o[j+1]-s)*d>0.3*slA*a0: ent.append(j+1)
                if mode=='me+con' and len(ent)>K: break
                if mode=='cho': break
            if mode=='cho' and win and j-i0+1>=win and not ent:
                if (o[j+1]-s)*d>0.3*slA*a0 and j+1<i1: ent.append(j+1)
                break
        for k in ent: rows.append((t[k],R_of(a,o[k],x,s,d,t[k],t1)))
        if mode=='cho' and not ent: rows.append((t0,np.nan))
    T=pd.DataFrame(rows,columns=['t','R']); miss=T.R.isna().sum(); T=T.dropna()
    return T,miss
a=sys.argv[1]; m=load5(a); cr=a!='xau'
F,sl,ref=((2,2,240 if a=='btc' else None) if cr else (3,3,180))
b45=build(m,45); D=-st_mql(b45,F); A=atr_rma(b45.high.values,b45.low.values,b45.close.values,14)
Rr=refdir(m,b45,ref) if ref else None; Tp=parent(a,b45,D,A,Rr,sl)
base=pd.DataFrame([(t0,R_of(a,o0,x,s,d,t0,t1)) for (t0,t1,x,s,d,c0,a0) in Tp for o0 in [b45.open.values[np.searchsorted(b45.index.values,t0)]] if t0>=1577836800],columns=['t','R'])
r,S,dd,nt=rep(base); print(f'{a}\tCHUẨN: vào ngay nến 45\'\t{nt} lệnh\t'+'/'.join(f'{v:+.0f}' for v in r)+f'\t{S:+.0f}R\tsụt {dd:.0f}R\tTB {base.R.mean():+.3f}',flush=True)
for tf in (15,5):
    bs=build(m,tf); n45=45//tf
    for Fc in (2,3):
        for mode,win,K,lab in (('cho',0,0,'chờ nhịp chỉnh, không có thì bỏ'),('cho',n45,0,'chờ tối đa 1 nến 45\''),('cho',3*n45,0,'chờ tối đa 3 nến 45\''),('me+con',0,1,'vào ngay + 1 lệnh con'),('me+con',0,2,'vào ngay + 2 lệnh con')):
            T,miss=test(a,Tp,bs,Fc,mode,win,K,sl); r,S,dd,nt=rep(T)
            print(f'{a}\t{tf}\' hs{Fc}\t{lab}\t{nt} lệnh (bỏ {miss})\t'+'/'.join(f'{v:+.0f}' for v in r)+f'\t{S:+.0f}R\tsụt {dd:.0f}R\tTB {T.R.mean():+.3f}',flush=True)
