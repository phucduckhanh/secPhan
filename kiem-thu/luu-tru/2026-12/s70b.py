# s70b: chỉ trễ điểm vào lệnh mẹ 45' (thoát giữ nguyên) để xem kết quả "chờ" có phải chỉ do trễ
exec(open('/home/user/scratch/s70.py').read().split("\na=sys.argv[1]")[-2])
a=sys.argv[1]; m=load5(a); cr=a!='xau'
F,sl,ref=((2,2,240 if a=='btc' else None) if cr else (3,3,180))
b45=build(m,45); D=-st_mql(b45,F); A=atr_rma(b45.high.values,b45.low.values,b45.close.values,14)
Rr=refdir(m,b45,ref) if ref else None; Tp=parent(a,b45,D,A,Rr,sl)
b5=build(m,5); o=b5.open.values; t=b5.index.values
for dl in (0,1,2,3,6,9,12,18,27):
    rows=[]
    for (t0,t1,x,s,d,c0,a0) in Tp:
        if t0<1577836800: continue
        k=np.searchsorted(t,t0)+dl
        if k<len(t) and t[k]<t1 and (o[k]-s)*d>0.3*sl*a0: rows.append((t[k],R_of(a,o[k],x,s,d,t[k],t1)))
    T=pd.DataFrame(rows,columns=['t','R']); r,S,dd,nt=rep(T)
    print(f'{a}\ttrễ {dl*5}\'\t{nt}\t'+'/'.join(f'{v:+.0f}' for v in r)+f'\t{S:+.0f}R\tsụt {dd:.0f}R',flush=True)
