# s47: rổ vàng + BTC + ETH, dùng hết ký quỹ, các cách chia rủi ro
exec(open('s41.py').read().split("for a,tr in T.items()")[0])
K=['xau','btc','eth']
s16.asset_of=lambda tag: tag
for k in K: s16.LEV[k]=200 if k=='xau' else 10
tr=sum([T[k] for k in K],[])
for lab,f,w in [('đều 1%',0.01,{}),('đều 1,5%',0.015,{}),('đều 2%',0.02,{}),
                ('vàng 2%, BTC 1%, ETH 1%',0.01,{'xau':2}),('vàng 3%, BTC 1%, ETH 1%',0.01,{'xau':3}),
                ('vàng 3%, BTC 1,5%, ETH 1%',0.01,{'xau':3,'btc':1.5}),('vàng 3%, BTC 2%, ETH 1%',0.01,{'xau':3,'btc':2}),
                ('vàng 4%, BTC 2%, ETH 1,5%',0.01,{'xau':4,'btc':2,'eth':1.5})]:
    r=s16.sim(tr,f,start='2020-01-01',end='2026-11-12',maxpos=5,maxmargin=1.0,stopout=0.5,w=w)
    c=r['curve']; yr=c.resample('YE').last(); y=((yr/yr.shift(1).fillna(1000)-1)*100).round().astype(int).tolist()
    print(f'{lab:26s} 1000$→{r["end"]:>11,.0f}$ {100*r["cagr"]:6.1f}%/năm sụt {100*r["dd"]:4.1f}% theo năm {y}',flush=True)
