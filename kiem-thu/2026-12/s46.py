# s46: chấp nhận rủi ro, bù giữa các mã: dùng hết ký quỹ + chia rủi ro theo mã (vàng nặng hơn), tìm mức lời cao nhất
exec(open('s41.py').read().split("for a,tr in T.items()")[0])
K=['xau','btc','eth','solusdt','adausdt']
s16.asset_of=lambda tag: tag
for k in K: s16.LEV[k]=200 if k=='xau' else 10
tr=sum([T[k] for k in K],[])
for f in [0.01,0.015,0.02,0.025]:
    for wx in [1,1.5,2,3]:
        for wc in [1,0.75]:
            w={'xau':wx,'btc':1,'eth':wc,'solusdt':wc,'adausdt':wc}
            r=s16.sim(tr,f,start='2020-01-01',end='2026-11-12',maxpos=5,maxmargin=1.0,stopout=0.5,w=w)
            print(f'gốc {100*f:3.1f}% | vàng x{wx} BTC x1 ETH/SOL/ADA x{wc}: 1000$→{r["end"]:>12,.0f}$ {100*r["cagr"]:6.1f}%/năm sụt {100*r["dd"]:4.1f}% năm tệ nhất {100*r["worst_year"]:6.1f}% {"CHÁY" if r["dead"] else ""}',flush=True)
