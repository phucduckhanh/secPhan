from s16 import *
base = res[('vàng 1h','gốc')] + res[('BTC 1h','gốc')] + res[('CP','gốc')]
def pr(lab, r): print(f'  {lab:46s} 1000$→{r["end"]:>10,.0f}$ CAGR={100*r["cagr"]:6.1f}% DD={100*r["dd"]:5.1f}% năm tệ={100*r["worst_year"]:6.1f}% bỏ={r["skipped"]}', flush=True)
print('== giới hạn số lệnh mở cùng lúc, rủi ro 1%')
for mp in [999, 12, 8, 6, 4]: pr(f'tối đa {mp} lệnh', sim(base, 0.01, maxpos=mp))
print('== trọng số: CP 0.5x (17 mã tương quan), vàng/BTC 1x')
for f in [0.01, 0.015, 0.02]: pr(f'f={f} CP x0.5', sim(base, f, w={'stk':0.5}))
for f in [0.01, 0.015]: pr(f'f={f} CP x0.5 tối đa 8 lệnh', sim(base, f, w={'stk':0.5}, maxpos=8))
print('== chia giai đoạn, rủi ro 1%')
for a,b in [('2020-01-01','2022-01-01'),('2022-01-01','2024-01-01'),('2024-01-01','2026-11-12')]:
    pr(f'{a[:4]}–{b[:4]} gốc 1%', sim(base, 0.01, start=a, end=b))
    pr(f'{a[:4]}–{b[:4]} CP x0.5 1.5%', sim(base, 0.015, start=a, end=b, w={'stk':0.5}))
