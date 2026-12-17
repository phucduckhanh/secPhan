from s16 import *
base = res[('vàng 1h','gốc')] + res[('BTC 1h','gốc')] + res[('CP','gốc')]
nog = res[('BTC 1h','gốc')] + res[('CP','gốc')]
def pr(lab, r): print(f'  {lab:40s} →{r["end"]:>10,.0f}$ CAGR={100*r["cagr"]:6.1f}% DD={100*r["dd"]:5.1f}% năm tệ={100*r["worst_year"]:6.1f}% bỏ={r["skipped"]}', flush=True)
for eq0 in [1000, 3000, 5000]:
    for f in [0.01, 0.015]:
        pr(f'vốn {eq0}$ lô tối thiểu, {100*f}%, 12 lệnh', sim(base, f, eq0=eq0, maxpos=12, lot=True))
    pr(f'vốn {eq0}$ lô tối thiểu, 1%, bỏ vàng', sim(nog, 0.01, eq0=eq0, maxpos=12, lot=True))
