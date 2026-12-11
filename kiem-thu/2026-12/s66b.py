exec(open('/home/user/scratch/s66.py').read().split("CFG={")[0])
def run2(a,b,D,A,R,sl,cond):
    o,h,l,c=[b[k].values for k in ('open','high','low','close')]
    hiN=pd.Series(h).shift(1).rolling(20).max().values; loN=pd.Series(l).shift(1).rolling(20).min().values
    R2=R.copy()
    for i in range(1,len(c)):
        if D[i]!=D[i-1] and R[i]!=D[i]:
            d=D[i]; strong={'bo':(d==1 and c[i]>hiN[i]) or (d==-1 and c[i]<loN[i]),'rng':(h[i]-l[i])>1.5*A[i],'all':True}[cond]
            if strong: R2[i]=d
    return run(a,b,D,A,R2,sl)[0]
for a,(F,sl,ref) in {'btc':(2,2,240),'xau':(3,3,180)}.items():
    b,D,A,R=prep(a,F,ref)
    for cond in ('bo','rng','all'):
        T=run2(a,b,D,A,R,sl,cond); r,s,dd,nt=rep(T)
        print(a,cond,nt,'/'.join(f'{v:+.0f}' for v in r),f'{s:+.0f}R sụt {dd:.0f}R',flush=True)
