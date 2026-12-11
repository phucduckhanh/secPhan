# s61: nhồi lệnh (vào thêm 1 đơn vị mỗi khi giá đi thêm step R, dời SL chung) trên rổ v3.2, TB 3 mốc nến, cộng R sau phí (R theo rủi ro đơn vị đầu)
exec(open('s60_base.py').read().split("def mk(")[0])
P={'btc':(240,2,2,'2018-06-01',True),'eth':(240,2,2,'2018-06-01',False),'xau':(180,3,3,'2020-01-01',True)}
S={}
for a,(Rm,F,sl,st,useq) in P.items():
    m=pd.read_pickle(f'/home/user/btdata/{a}/m15.pkl') if a not in ('xau','btc') else load(a,'m15'); m=m[m.index>=st]
    hr=rs2(m,Rm,0)
    for off in [0,15,30]:
        df=rs2(m,45,off); fR=htf(df,hr,supertrend(hr,10,3)).fillna(0).values.astype(int)
        s=supertrend(df,10,F).values; fl=np.sign(np.diff(s,prepend=s[0])).astype(int)
        S[(a,off)]=(df,(np.where(fR==fl,fl,0) if useq else fl).astype(int),fl,sl)
for lab,adds,step,mv in [('1 lệnh (hiện tại)',0,1,True),('nhồi 1 lần mỗi +1R, dời SL',1,1,True),('nhồi 2 lần mỗi +1R, dời SL',2,1,True),('nhồi 3 lần mỗi +1R, dời SL',3,1,True),('nhồi 2 lần mỗi +2R, dời SL',2,2,True),('nhồi 2 lần mỗi +1R, giữ SL',2,1,False)]:
    res=[]
    for off in [0,15,30]:
        tr=[]
        for a in P:
            df,sig,fl,sl=S[(a,off)]; tr+=run(df,'xau' if a=='xau' else 'btc',sig,fl,stop_atr=sl,adds=adds,step=step,mv=mv,tag=a)
        t=pd.DataFrame(tr); t=t[(t.t>='2020-01-01')&(t.t<'2026-11-13')].sort_values('tx')
        c=t.R.cumsum(); dd=(c.cummax().clip(lower=0)-c).max(); y=t.groupby(t.tx.dt.year).R.sum()
        res.append((t.R.sum(),dd,y.min()))
    r=np.array(res)
    print(f'{lab:30s}: tổng {r[:,0].mean():+5.0f}R (thấp {r[:,0].min():+4.0f}) | sụt {r[:,1].mean():4.0f}R | năm tệ {r[:,2].mean():+4.0f}R | lời/sụt mốc xấu {r[:,0].min()/r[:,1].max():.1f}',flush=True)
