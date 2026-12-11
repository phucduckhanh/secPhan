# s42: tối đa 5 lệnh mở cùng lúc; chọn rổ và mức rủi ro cho lời cao nhất
exec(open('s41.py').read().split("for a,tr in T.items()")[0])
base=['xau','btc','eth']
R={'vàng+BTC+ETH':base,'vàng+BTC+ETH+ADA':base+['adausdt'],'vàng+BTC+ETH+SOL+ADA':base+['solusdt','adausdt'],'vàng+BTC+ETH+SOL+ADA+AVAX':base+['solusdt','adausdt','avaxusdt'],'BTC+ETH+SOL+ADA+AVAX':['btc','eth','solusdt','adausdt','avaxusdt']}
for lab,ks in R.items():
    tr=sum([T[k] for k in ks],[])
    for f in [0.01,0.015,0.02]:
        for mp in [5,12]:
            r=s16.sim(tr,f,start='2020-01-01',end='2026-11-12',maxpos=mp)
            print(f'{lab:28s} rủi ro {100*f:.1f}% tối đa {mp:2d} lệnh: {100*r["cagr"]:6.1f}%/năm sụt {100*r["dd"]:4.1f}%',flush=True)
