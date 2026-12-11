# s76: nến đảo chiều để vào sớm hơn Supertrend (người dùng 11/12 13:42). 45', 2020–11/2026, cộng R sau phí + swap.
exec(open('./s69.py').read().split("a=sys.argv[1]")[0])
a=sys.argv[1]; cr=a!='xau'
import os
OFF=int(os.environ.get('OFF','0')); m=load5(a); m.index=m.index+pd.Timedelta(minutes=OFF); b=build(m,45)
o,h,l,c=[b[k].values for k in ('open','high','low','close')]
sec=m.index.as_unit('s').asi8
vv=m.volume.groupby((np.asarray(sec)//2700)*2700).sum()
v=vv.reindex(np.asarray(b.index.values,dtype='int64')).fillna(0).values; t=b.index.values; n=len(c)
A=atr_rma(h,l,c,14)
F,SL=(2,2) if cr else (3,3)
D=-st_mql(b,F)
R=None if a=='eth' else refdir(m,b,240 if cr else 180)
body=np.abs(c-o); rng=h-l+1e-12; up_w=h-np.maximum(o,c); lo_w=np.minimum(o,c)-l
lo20=pd.Series(l).rolling(20).min().values; hi20=pd.Series(h).rolling(20).max().values
vma=pd.Series(v).rolling(20).mean().values
rsi=None
dlt=np.diff(c,prepend=c[0]); g=pd.Series(np.clip(dlt,0,None)).ewm(alpha=1/14,adjust=False).mean(); ls=pd.Series(np.clip(-dlt,0,None)).ewm(alpha=1/14,adjust=False).mean(); rsi=(100-100/(1+g/ls)).values
def sh(x,k): return np.r_[np.full(k,np.nan),x[:-k]]
o1,c1,h1,l1=sh(o,1),sh(c,1),sh(h,1),sh(l,1); o2,c2=sh(o,2),sh(c,2)
pat={}
pat['nhấn chìm']=(np.where((c>o)&(c1<o1)&(c>=o1)&(o<=c1)&(body>0.5*A),1,0)+np.where((c<o)&(c1>o1)&(c<=o1)&(o>=c1)&(body>0.5*A),-1,0))
pat['búa/pin']=(np.where((lo_w>=2*body)&(lo_w>=0.6*rng)&(rng>0.8*A),1,0)+np.where((up_w>=2*body)&(up_w>=0.6*rng)&(rng>0.8*A),-1,0))
pat['sao mai/hôm']=(np.where((c2<o2)&(np.abs(c1-o1)<0.3*np.abs(c2-o2))&(c>o)&(c>(o2+c2)/2),1,0)+np.where((c2>o2)&(np.abs(c1-o1)<0.3*np.abs(c2-o2))&(c<o)&(c<(o2+c2)/2),-1,0))
pat['xuyên/mây đen']=(np.where((c1<o1)&(c>o)&(o<l1)&(c>(o1+c1)/2)&(c<o1),1,0)+np.where((c1>o1)&(c<o)&(o>h1)&(c<(o1+c1)/2)&(c>o1),-1,0))
pat['tất cả']=np.sign(sum(pat.values()))
def ctx(P,kind):
    P=P.copy()
    ext=np.where(P==1,l<=sh(lo20,1)*1.0+0.3*A,np.where(P==-1,h>=sh(hi20,1)-0.3*A,False))   # ở đáy/đỉnh 20 nến
    if 'đáy' in kind: P=np.where(ext,P,0)
    if 'vol' in kind: P=np.where(v>vma,P,0)
    if 'rsi' in kind: P=np.where(((P==1)&(np.nanmin(np.c_[rsi,sh(rsi,1),sh(rsi,2)],1)<35))|((P==-1)&(np.nanmax(np.c_[rsi,sh(rsi,1),sh(rsi,2)],1)>65)),P,0)
    if 'qc' in kind and R is not None: P=np.where(R==P,P,0)
    return P
def sim(P,mode,stop='nến'):
    # P: tín hiệu nến đảo chiều (1/-1) ngược hướng Supertrend hiện tại -> vào sớm. Thoát khi Supertrend đổi chiều ngược lệnh hoặc SL.
    p=0; e=s=rk=0.0; ti=0; out=[]; early=0; first=[]
    for i in range(30,n-1):
        if p!=0 and i>ti and ((p==1 and l[i]<=s) or (p==-1 and h[i]>=s)):
            px=o[i] if ((p==1 and o[i]<s) or (p==-1 and o[i]>s)) else s
            out.append((t[ti],p,(px-e)*p/rk,e/rk,(t[i]-t[ti])/86400,early)); p=0
        flip=D[i]!=D[i-1]; d=D[i]
        if p!=0 and flip and d!=p:
            out.append((t[ti],p,(o[i+1]-e)*p/rk,e/rk,(t[i+1]-t[ti])/86400,early)); p=0
        # lệnh sớm chưa được Supertrend xác nhận mà đã quá N nến thì bỏ
        if p!=0 and early and 'N' in mode and D[i]!=p and i-ti>=mode['N']:
            out.append((t[ti],p,(o[i+1]-e)*p/rk,e/rk,(t[i+1]-t[ti])/86400,early)); p=0
        act=0
        if p==0 and not np.isnan(A[i]):
            if flip and (R is None or R[i]==d): act=d; early=0
            elif mode.get('sớm') and P[i]!=0 and P[i]!=D[i]: act=P[i]; early=1
        elif p!=0 and mode.get('đảo') and P[i]!=0 and P[i]==-p and D[i]==p:
            out.append((t[ti],p,(o[i+1]-e)*p/rk,e/rk,(t[i+1]-t[ti])/86400,early)); p=0; act=P[i]; early=1
        elif p!=0 and mode.get('thoát') and P[i]!=0 and P[i]==-p:
            out.append((t[ti],p,(o[i+1]-e)*p/rk,e/rk,(t[i+1]-t[ti])/86400,early)); p=0
        if act:
            e=o[i+1]
            if early and stop=='nến': s=(min(l[i],l[i-1]) if act==1 else max(h[i],h[i-1]))-act*0.2*A[i]
            else: s=c[i]-act*SL*A[i]
            rk=(e-s)*act
            if rk>0.3*A[i]: p=act; ti=i+1
    T=pd.DataFrame(out,columns=['t','d','g','lev','days','early'])
    T['R']=T.g-FEE[a]/100*T.lev-SWAP[a]*T.days/365*T.lev
    return T[T.t>=1577836800]
SEL=os.environ.get('SEL')
def line(name,T):
    if SEL and name.strip() not in SEL.split('|'): return
    r,s,dd,nt=rep(T); E=T[T.early==1]
    es=f'sớm {len(E)} lệnh {E.R.sum():+.0f}R thắng {100*(E.g>0).mean():.0f}%' if len(E) else ''
    print(f'{a}\t{name:42s}\t{nt}\t'+'/'.join(f'{x:+.0f}' for x in r)+f'\t{s:+.0f}R\tsụt {dd:.0f}R\t{es}',flush=True)
line('CHUẨN robot 45\'',sim(np.zeros(n,int),{}))
for pn in ['nhấn chìm','búa/pin','sao mai/hôm','xuyên/mây đen','tất cả']:
    for kind in ['đáy','đáy vol','đáy rsi','đáy qc','đáy rsi qc']:
        Q=ctx(pat[pn],kind)
        line(f'vào sớm {pn} [{kind}] SL nến',sim(Q,{'sớm':1}))
        line(f'vào sớm {pn} [{kind}] SL ATR',sim(Q,{'sớm':1},'atr'))
        line(f'vào sớm+bỏ sau 6 nến {pn} [{kind}]',sim(Q,{'sớm':1,'N':6}))
    Q=ctx(pat[pn],'đáy rsi')
    line(f'đảo lệnh khi gặp {pn} [đáy rsi]',sim(Q,{'sớm':1,'đảo':1}))
    line(f'chỉ thoát sớm khi gặp {pn} [đáy rsi]',sim(Q,{'thoát':1}))
