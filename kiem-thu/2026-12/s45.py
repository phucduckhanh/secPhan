# s45: dùng hết ký quỹ (full margin) — rổ vàng+BTC+ETH+SOL+ADA lướt 45', đòn bẩy Pepperstone (vàng 1:200, crypto 1:10), cháy khi mức ký quỹ < 50%
exec(open('s41.py').read().split("for a,tr in T.items()")[0])
K=['xau','btc','eth','solusdt','adausdt']
s16.asset_of=lambda tag: 'xau' if tag=='xau' else 'btc'
tr=sum([T[k] for k in K],[])
for mm in [0.5,1.0]:
    for f in [0.01,0.015,0.02,0.03,0.05,0.075,0.10]:
        r=s16.sim(tr,f,start='2020-01-01',end='2026-11-12',maxpos=5,maxmargin=mm,stopout=0.5)
        print(f'ký quỹ tối đa {int(mm*100):3d}% vốn | rủi ro {100*f:4.1f}%/lệnh: 1000$→{r["end"]:>14,.0f}$ {100*r["cagr"]:7.1f}%/năm sụt {100*r["dd"]:5.1f}% năm tệ nhất {100*r["worst_year"]:6.1f}% ký quỹ thấp nhất {100*r["minml"]:6.0f}% bỏ/thu nhỏ {r["skipped"]:4d} {"CHÁY" if r["dead"] else ""}',flush=True)
