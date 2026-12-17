# s74: vàng 45' - lệnh BÁN ngược quy chiếu 3 giờ (đang bị bỏ) theo năm
exec(open('/home/user/scratch/s66.py').read().split("CFG={")[0])
b,D,A,R=prep('xau',3,180)
Rs=np.where(D==-1,-1,R)   # cho phép BÁN bất kể quy chiếu
Ra=np.where(True,D,R)     # bỏ hẳn lọc
for name,RR in (('chuẩn',R),('thêm BÁN ngược',Rs),('bỏ lọc',None)):
    T,_,_=run('xau',b,D,A,RR,3); T=T[T.t>=1577836800]; T['y']=pd.to_datetime(T.t,unit='s').dt.year
    r,s,dd,nt=rep(T); print(name,nt,f'{s:+.1f}R sụt {dd:.1f}R',' '.join(f'{y}:{v:+.1f}' for y,v in T.groupby('y').R.sum().items()))
