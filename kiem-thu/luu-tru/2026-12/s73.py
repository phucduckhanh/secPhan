# s72: hệ thống ĐỘC LẬP cho khung 15' và 5' (không dựa 45'), nhiều kiểu chiến lược, sau phí + swap
exec(open('/home/user/scratch/s69.py').read().split("a=sys.argv[1]")[0])
def ema(x,n): return pd.Series(x).ewm(span=n,adjust=False).mean().values
def rsi(c,n):
    d=np.diff(c,prepend=c[0]); up=pd.Series(np.maximum(d,0)).ewm(alpha=1/n,adjust=False).mean(); dn=pd.Series(np.maximum(-d,0)).ewm(alpha=1/n,adjust=False).mean()
    return (100-100/(1+up/dn.replace(0,np.nan))).fillna(50).values
def sim(a,b,A,sig,exL,exS,slk,tpk=0,tmax=0,slpx=None,flat=None):
    o,h,l,c=[b[k].values for k in ('open','high','low','close')]; t=b.index.values; n=len(c); p=0; out=[]
    def close(i,px):
        out.append((t[ti],(px-e)*p/rk,e/rk,(t[i]-t[ti])/86400))
    for i in range(210,n-1):
        if p!=0 and i>ti:
            if (p==1 and l[i]<=s) or (p==-1 and h[i]>=s):
                close(i,o[i] if ((p==1 and o[i]<s) or (p==-1 and o[i]>s)) else s); p=0
            elif tp and ((p==1 and h[i]>=tp) or (p==-1 and l[i]<=tp)):
                close(i,o[i] if ((p==1 and o[i]>tp) or (p==-1 and o[i]<tp)) else tp); p=0
        if p!=0 and ((p==1 and exL[i]) or (p==-1 and exS[i]) or (tmax and i-ti+1>=tmax) or (flat is not None and flat[i]) or sig[i]==-p):
            close(i+1,o[i+1]); p=0
        if p==0 and sig[i]!=0 and not np.isnan(A[i]) and (flat is None or not flat[i]):
            d=sig[i]; e=o[i+1]; s=(slpx[i] if slpx is not None and not np.isnan(slpx[i]) else c[i]-d*slk*A[i]); rk=(e-s)*d
            if rk>0.2*A[i]:
                p=d; ti=i+1; tp=e+d*tpk*rk if tpk else 0
    T=pd.DataFrame(out,columns=['t','g','lev','days'])
    T['R']=T.g-FEE[a]/100*T.lev-SWAP[a]*T.days/365*T.lev
    return T[T.t>=1577836800]
END=1794528000; Y2=END-2*31557600; M6=END-182*86400
def row(a,tf,name,T):
    r,s,dd,nt=rep(T); return dict(ma=a,tf=tf,kieu=name,n=nt,win=(T.R>0).mean()*100 if nt else 0,p1=r[0],p2=r[1],p3=r[2],Rall=s,dd=dd,avg=T.R.mean() if nt else 0,R2y=T[T.t>=Y2].R.sum(),R6m=T[T.t>=M6].R.sum(),n2y=int((T.t>=Y2).sum()))
def loadsym(a,tf):
    if tf==1:
        p={'btc':'/home/user/btdata/btcusdt/m1.pkl','eth':'/home/user/btdata/ethusdt/m1.pkl','xau':'/home/user/btdata/xau5/m1.pkl','eurusd':'/home/user/btdata/eurusd/m1.pkl'}[a]
    elif a in ('btc','eth','xau'): return load5(a)
    else: p=f'/home/user/btdata/{a}/m5.pkl'
    m=pd.read_pickle(p); return m[m.index>='2019-10-01']
def runall(a,m,tf,out):
    b=build(m,tf); o,h,l,c=[b[k].values for k in ('open','high','low','close')]; A=atr_rma(h,l,c,14); Z=np.zeros(len(c),bool)
    e200=ema(c,200); up=c>e200
    tod=(b.index.values%86400)//60   # phút trong ngày UTC
    cases=[]
    for F in (2,3,4):
        D=-st_mql(b,F); fl=np.r_[0,(D[1:]!=D[:-1])]*D
        cases.append((f'Supertrend hs{F}',fl,Z,Z,2,0,0,None,None))
        cases.append((f'Supertrend hs{F} + EMA200',np.where((fl==1)&up,1,np.where((fl==-1)&~up,-1,0)),(D==-1),(D==1),2,0,0,None,None))
    for N in (20,55):
        hi=pd.Series(h).rolling(N).max().shift(1).values; lo=pd.Series(l).rolling(N).min().shift(1).values
        hi2=pd.Series(h).rolling(N//2).max().shift(1).values; lo2=pd.Series(l).rolling(N//2).min().shift(1).values
        sg=np.where(c>hi,1,np.where(c<lo,-1,0))
        cases.append((f'Phá kênh {N} nến',sg,c<lo2,c>hi2,2,0,0,None,None))
        cases.append((f'Phá kênh {N} nến + EMA200',np.where((sg==1)&up,1,np.where((sg==-1)&~up,-1,0)),c<lo2,c>hi2,2,0,0,None,None))
    mid=pd.Series(c).rolling(20).mean().values; sd=pd.Series(c).rolling(20).std().values
    sg=np.where((c<mid-2*sd)&up,1,np.where((c>mid+2*sd)&~up,-1,0))
    cases.append(('Bollinger bắt hồi thuận EMA200',sg,c>=mid,c<=mid,1.5,0,20,None,None))
    sg=np.where(c<mid-2*sd,1,np.where(c>mid+2*sd,-1,0))
    cases.append(('Bollinger bắt hồi hai chiều',sg,c>=mid,c<=mid,1.5,0,20,None,None))
    r2=rsi(c,2); sg=np.where((r2<10)&up,1,np.where((r2>90)&~up,-1,0))
    cases.append(('RSI2 bắt hồi thuận EMA200',sg,r2>70,r2<30,2,0,10,None,None))
    for so,lab in ((13*60+30,'NY 13:30'),(7*60 if a=='xau' else 0,'London 07:00' if a=='xau' else 'UTC 00:00')):
        for rm in (30,60):
            k=rm//tf; inR=(tod>=so)&(tod<so+rm); end=(tod>=so+rm)&(tod<so+rm+tf)
            day=b.index.values//86400
            g=pd.DataFrame({'d':day,'h':np.where(inR,h,np.nan),'l':np.where(inR,l,np.nan)}).groupby('d')
            RH=g.h.transform('max').values; RL=g.l.transform('min').values
            after=(tod>=so+rm)&(tod<so+rm+180)
            sg=np.where(after&(c>RH),1,np.where(after&(c<RL),-1,0))
            # chỉ lệnh đầu tiên mỗi ngày
            first=np.zeros(len(c),int); seen=set()
            for i in np.nonzero(sg)[0]:
                if day[i] not in seen: first[i]=sg[i]; seen.add(day[i])
            slp=np.where(first==1,RL,np.where(first==-1,RH,np.nan))
            flat=(tod>=so+rm+240-tf)&(tod<so+rm+240)
            for tpk in (0,2):
                cases.append((f'Phá vùng mở phiên {lab} {rm}\' TP{tpk or "-"}',first,Z,Z,0,tpk,0,slp,flat))
    for name,sg,eL,eS,slk,tpk,tmax,slp,flat in cases:
        T=sim(a,b,A,sg,eL,eS,slk,tpk,tmax,slp,flat); r,s,dd,nt=rep(T)
        T=T; out.append(row(a,tf,name,T)); print(f'{a}\t{tf}\'\t{name}\t{nt} lệnh\tthắng {(T.R>0).mean()*100:.0f}%\t'+'/'.join(f'{v:+.0f}' for v in r)+f'\t{s:+.0f}R\tsụt {dd:.0f}R\tTB {T.R.mean():+.3f}',flush=True)

a=sys.argv[1]; tfs=[int(x) for x in sys.argv[2].split(',')]
FEE['eurusd']=0.008; SWAP['eurusd']=0.02
if a not in FEE: FEE[a]=0.12; SWAP[a]=0.18
out=[]
for tf in tfs:
    m=loadsym(a,tf); runall(a,m,tf,out)
pd.DataFrame(out).to_csv(f'/home/user/scratch/s73_{a}_{sys.argv[2].replace(",","-")}.csv',index=False)
