# s44: bảng lời từng mã, cùng vốn đầu 1.000 USD, rủi ro 1%/lệnh (lãi kép), lướt 45', 2020–11/2026
exec(open('s41.py').read().split("for a,tr in T.items()")[0])
N={'xau':'Vàng','btc':'BTC','eth':'ETH','solusdt':'SOL','adausdt':'ADA','avaxusdt':'AVAX','linkusdt':'LINK','xrpusdt':'XRP','bnbusdt':'BNB','dogeusdt':'DOGE'}
rows=[]
for k,nm in N.items():
    r=s16.sim(T[k],0.01,start='2020-01-01',end='2026-11-12',maxpos=5); c=r['curve']
    yr=c.resample('YE').last(); y=(yr/yr.shift(1).fillna(1000)-1)*100
    rows.append([nm]+[round(v) for v in y.values]+[round(r['end']),round(100*r['cagr'],1),round(100*r['dd'])])
cols=['Mã']+[str(i.year) for i in yr.index]+['1.000$ thành','%/năm','Sụt lớn nhất %']
df=pd.DataFrame(rows,columns=cols).sort_values('%/năm',ascending=False); df.to_csv('s44.csv',index=False); print(df.to_string(index=False))
