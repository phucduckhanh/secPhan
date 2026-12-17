exec(open('s61.py').read().split("for lab,adds")[0])
import s16
for lab,adds in [('1 lệnh',0),('nhồi 1 lần',1),('nhồi 2 lần',2)]:
    for f in [0.01,0.02]:
        tr=[]
        for a in P:
            df,sig,fl,sl=S[(a,0)]; tr+=run(df,'xau' if a=='xau' else 'btc',sig,fl,stop_atr=sl,adds=adds,step=1,mv=True,tag={'btc':'BTC','eth':'BTC eth','xau':'vàng'}[a])
        r=s16.sim(tr,f,start='2020-01-01',end='2026-11-12',maxpos=12,maxmargin=1.0)
        print(f'{lab:10s} rủi ro {100*f:.0f}%/lệnh: {100*r["cagr"]:.0f}%/năm sụt {100*r["dd"]:.0f}% năm tệ {100*r["worst_year"]:.0f}% bỏ {r["skipped"]}',flush=True)
