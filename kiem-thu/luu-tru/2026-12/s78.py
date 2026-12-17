# s78: SL theo chính chỉ báo (đường Supertrend) thay vì k×ATR (người dùng 11/12 13:46). 45', robot (quy chiếu), sau phí + swap, cộng R.
exec(open('./s69.py').read().split("a=sys.argv[1]")[0])
import os,warnings; warnings.filterwarnings('ignore')
a=sys.argv[1]; cr=a!='xau'; OFF=int(os.environ.get('OFF','0'))
m=load5(a); m.index=m.index+pd.Timedelta(minutes=OFF); b=build(m,45)
o,h,l,c=[b[k].values for k in ('open','high','low','close')]; t=b.index.values; n=len(c)
F,SL=(2,2) if cr else (3,3)
def stl(F,L=10):
    a_=atr_rma(h,l,c,L); d=np.ones(n,int); ln=np.full(n,np.nan); pu=pl=ps=0.0
    for i in range(n):
        if np.isnan(a_[i]): continue
        src=(h[i]+l[i])/2; up=src+F*a_[i]; lo=src-F*a_[i]; pc=c[i-1] if i>0 else c[i]
        lo=lo if (lo>pl or pc<pl) else pl; up=up if (up<pu or pc>pu) else pu
        if i==0 or np.isnan(a_[i-1]): dd=1
        elif ps==pu: dd=-1 if c[i]>up else 1
        else: dd=1 if c[i]<lo else -1
        d[i]=dd; ln[i]=lo if dd==-1 else up; pu,pl,ps=up,lo,ln[i]
    return -d,ln   # +1 tăng
D,LN=stl(F); A=atr_rma(h,l,c,14)
R=None if a=='eth' else refdir(m,b,240 if cr else 180)
def sim(mode,k=SL,buf=0.0):
    p=0; e=s=rk=0.0; ti=0; out=[]
    for i in range(30,n-1):
        if p!=0 and i>ti:
            if mode=='trail' : s=LN[i-1]-p*buf*A[i-1] if D[i-1]==p else s
            if mode!='none' and ((p==1 and l[i]<=s) or (p==-1 and h[i]>=s)):
                px=o[i] if ((p==1 and o[i]<s) or (p==-1 and o[i]>s)) else s
                out.append((t[ti],p,(px-e)*p/rk,e/rk,(t[i]-t[ti])/86400)); p=0
        flip=D[i]!=D[i-1]; d=D[i]
        if p!=0 and flip and d!=p:
            out.append((t[ti],p,(o[i+1]-e)*p/rk,e/rk,(t[i+1]-t[ti])/86400)); p=0
        if p==0 and flip and not np.isnan(A[i]) and (R is None or R[i]==d):
            e=o[i+1]
            if mode=='atr': s=c[i]-d*k*A[i]
            else: s=LN[i]-d*buf*A[i]
            rk=(e-s)*d
            if rk>0.1*A[i]: p=d; ti=i+1
    T=pd.DataFrame(out,columns=['t','d','g','lev','days'])
    T['R']=T.g-FEE[a]/100*T.lev-SWAP[a]*T.days/365*T.lev
    return T[T.t>=1577836800]
def line(name,T):
    r,s,dd,nt=rep(T); print(f'{a}\t{OFF}\t{name}\t{nt}\t'+'/'.join(f'{x:+.0f}' for x in r)+f'\t{s:+.0f}R\tsụt {dd:.0f}R\tTB {T.R.mean():+.3f}R\tthắng {100*(T.g>0).mean():.0f}%\tlỗ ≤-1R {100*(T.g<=-1).mean():.0f}%',flush=True)
line(f'CHUẨN SL {SL} ATR (cố định)',sim('atr'))
for k in (1,1.5,2.5,3,4): line(f'SL {k} ATR (cố định)',sim('atr',k))
line('SL = đường Supertrend lúc vào (cố định)',sim('line'))
for bf in (0.25,0.5): line(f'SL = đường Supertrend lúc vào − {bf} ATR',sim('line',buf=bf))
line('SL kéo theo đường Supertrend (chạm là thoát)',sim('trail'))
for bf in (0.25,0.5): line(f'SL kéo theo đường Supertrend − {bf} ATR',sim('trail',buf=bf))
line('Không SL, chỉ thoát khi đóng qua đường (1R = tới đường)',sim('none'))
