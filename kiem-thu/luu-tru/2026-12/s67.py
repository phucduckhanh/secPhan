# s67: tìm thêm mã có lợi cho danh sách. Crypto 45' tham số v3.2 (hs2, SL2, QC 4h), cộng R sau phí + swap giả định.
# CP Mỹ nến ngày v3.2 (hs3,5, SL2, chỉ MUA). Theo giai đoạn 2020–23 / 2024–25 / 2026.
exec(open('/home/user/scratch/s66.py').read().split("CFG={")[0])
import glob
def run_side(a,b,D,A,R,sl,side=0,fee=None,swap=None):
    if fee: FEE[a]=fee
    if swap is not None: SWAP[a]=swap
    if side: D=D.copy(); # chỉ MUA: coi nến giảm là đứng ngoài -> dùng R giả bằng 1
    if side==1: R=np.ones(len(D),int)
    return run(a,b,D,A,R,sl)[0]
print('=== Crypto 45\' (QC 4 giờ | không lọc QC)')
res=[]
for a in ['btc','eth','solusdt','bnbusdt','xrpusdt','dogeusdt','adausdt','linkusdt','avaxusdt','ltcusdt','bchusdt','dotusdt','xlmusdt','uniusdt','trxusdt']:
    FEE.setdefault(a,0.06 if a in('btc','eth') else 0.12); SWAP.setdefault(a,0.18)
    out=[]
    for ref in (240,None):
        b,D,A,R=prep(a,2,ref); T=run(a,b,D,A,R,2)[0]; T=T[T.t>=1577836800]
        r,s,dd,nt=rep(T); out.append((r,s,dd,nt))
    yrs=(1794528000-max(1577836800,int(b.index.values[200])))/31557600
    (r,s,dd,nt),(r2,s2,dd2,nt2)=out
    print(f'{a}\t{yrs:.1f} năm\tQC: '+'/'.join(f'{v:+.0f}' for v in r)+f' = {s:+.0f}R ({s/yrs:+.0f}R/năm) sụt {dd:.0f}R\t| không lọc: '+'/'.join(f'{v:+.0f}' for v in r2)+f' = {s2:+.0f}R ({s2/yrs:+.0f}/năm) sụt {dd2:.0f}R',flush=True)
print('=== CP Mỹ nến ngày, chỉ MUA (hs 3,5, SL 2 ATR, phí 0,02%, swap 7%/năm)')
for f in sorted(glob.glob('/home/user/usst/*/*/*.csv')):
    a=f.split('/')[-1][:-4]; x=pd.read_csv(f,parse_dates=['Date']); x=x[x.Date>='2018-01-01']
    b=pd.DataFrame({'open':x.Open.values,'high':x.High.values,'low':x.Low.values,'close':x.Close.values},index=(x.Date.values.astype('datetime64[s]').astype('int64')))
    D=-st_mql(b,3.5); A=atr_rma(b.high.values,b.low.values,b.close.values,14)
    FEE[a]=0.02; SWAP[a]=0.07
    T=run(a,b,D,A,np.ones(len(D),int),2)[0]; T=T[T.t>=1577836800]; r,s,dd,nt=rep(T)
    print(f'{a}\t{nt} lệnh\t'+'/'.join(f'{v:+.0f}' for v in r)+f'\t{s:+.0f}R\tsụt {dd:.0f}R',flush=True)
