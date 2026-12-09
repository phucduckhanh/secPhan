from s16 import *
base = res[('vàng 1h','gốc')] + res[('BTC 1h','gốc')] + res[('CP','gốc')]
def pr(lab, r): print(f'  {lab:30s} 1000$→{r["end"]:>10,.0f}$ CAGR={100*r["cagr"]:6.1f}% DD={100*r["dd"]:5.1f}% năm tệ={100*r["worst_year"]:6.1f}% bỏ={r["skipped"]}', flush=True)
for mp in [10,12,15]:
    for f in [0.0075,0.01,0.0125,0.015]: pr(f'tối đa {mp} lệnh, {100*f}%', sim(base, f, maxpos=mp))
for a,b in [('2020-01-01','2022-01-01'),('2022-01-01','2024-01-01'),('2024-01-01','2026-11-12')]:
    pr(f'{a[:4]}–{b[:4]} 12 lệnh 1%', sim(base, 0.01, start=a, end=b, maxpos=12))
