# s68: danh sách đầy đủ, xếp hạng theo tiêu chí mục 49 (2 năm gần nhất, dương 6 tháng gần nhất và cả kỳ), lọc 5 mã
exec(open('/home/user/scratch/s66.py').read().split("CFG={")[0])
import glob
END=1794528000; Y2=END-2*31557600; M6=END-182*86400
rows=[]; series={}
def add(name,grp,T,b,pos):
    T=T[T.t>=1577836800]
    r2=T[T.t>=Y2].R.sum(); r6=T[T.t>=M6].R.sum(); n2=(T.t>=Y2).sum(); al=T.R.sum()
    rows.append((name,grp,r2,r6,al,n2))
    s=pd.Series(pos,index=pd.to_datetime(b.index.values,unit='s')).resample('1D').last().ffill(); series[name]=s
CR={'btc':240,'eth':None,'xau':180}
for a in ['btc','eth','xau','solusdt','bnbusdt','xrpusdt','dogeusdt','adausdt','linkusdt','avaxusdt','ltcusdt','bchusdt','dotusdt','xlmusdt','uniusdt','trxusdt']:
    F,sl=(3,3) if a=='xau' else (2,2); ref=CR.get(a,240)
    FEE.setdefault(a,0.12); SWAP.setdefault(a,0.18)
    b,D,A,R=prep(a,F,ref); T,pos,_=run(a,b,D,A,R,sl); add(a.replace('usdt','').upper(),'vàng' if a=='xau' else 'crypto 45\'',T,b,pos)
for f in sorted(glob.glob('/home/user/usst/*/*/*.csv')):
    a=f.split('/')[-1][:-4]; x=pd.read_csv(f,parse_dates=['Date']); x=x[x.Date>='2018-01-01']
    b=pd.DataFrame({'open':x.Open.values,'high':x.High.values,'low':x.Low.values,'close':x.Close.values},index=(x.Date.values.astype('datetime64[s]').astype('int64')))
    D=-st_mql(b,3.5); A=atr_rma(b.high.values,b.low.values,b.close.values,14); FEE[a]=0.02; SWAP[a]=0.07
    T,pos,_=run(a,b,D,A,np.ones(len(D),int),2); add(a,'CP Mỹ ngày',T,b,pos)
df=pd.DataFrame(rows,columns=['ma','nhom','R2y','R6m','Rall','n2y']).sort_values('R2y',ascending=False)
df['dat']=(df.R2y>0)&(df.R6m>0)&(df.Rall>0)&(df.n2y>=4)
print(df.round(1).to_string(index=False))
# chọn 5: lần lượt theo R2y, bỏ mã tương quan vị thế > 0.6 với mã đã chọn
P=pd.DataFrame(series).loc['2024-12-01':].fillna(0)
pick=[]
for m in df[df.dat].ma:
    if all(P[m].corr(P[p])<0.6 for p in pick): pick.append(m)
    if len(pick)==5: break
print('CHỌN:',pick)
print(P[[m for m in df[df.dat].ma]].corr().round(2).to_string())
