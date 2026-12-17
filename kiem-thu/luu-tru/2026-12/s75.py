# s75: khung nhỏ 1'/5'/15' độc lập, thử từng khung quy chiếu lớn hơn (người dùng 11/12 10:48). Supertrend(10,F), SL 2 ATR, cộng R sau phí + swap.
exec(open('./s69.py').read().split("a=sys.argv[1]")[0])
def ema(x,n): return pd.Series(x).ewm(span=n,adjust=False).mean().values
a=sys.argv[1]; tf=int(sys.argv[2]); cr=a!='xau'
if tf==1:
    m=pd.read_pickle({'btc':'/home/user/btdata/btcusdt/m1.pkl','eth':'/home/user/btdata/ethusdt/m1.pkl','xau':'/home/user/btdata/xau5/m1.pkl'}[a]); m=m[m.index>='2019-10-01']
else: m=load5(a)
big=240 if cr else 180
REFS={1:[5,15,45,60,big],5:[15,45,60,90,big],15:[45,60,90,big]}[tf]
b=build(m,tf); A=atr_rma(b.high.values,b.low.values,b.close.values,14)
c=b.close.values; up=np.where(c>ema(c,200),1,-1); up=np.r_[0,up[:-1]]*0+up
rd={r:refdir(m,b,r) for r in REFS}
for F in (2,3,4):
    D=-st_mql(b,F)
    cases=[('không',None),('EMA200',up)]+[(f'{r}\'' if r<60 else f'{r/60:g} giờ',rd[r]) for r in REFS]
    for name,R in cases:
        T=run(a,b,D,A,R,2)[0]; T=T[T.t>=1577836800]; r,s,dd,nt=rep(T)
        print(f'{a}\t{tf}\'\ths{F}\tquy chiếu {name}\t{nt} lệnh\t'+'/'.join(f'{v:+.0f}' for v in r)+f'\t{s:+.0f}R\tsụt {dd:.0f}R',flush=True)
