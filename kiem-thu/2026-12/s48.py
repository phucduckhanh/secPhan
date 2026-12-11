# s48: thống kê theo TỪNG LỆNH khuyến nghị rồi cộng lại (không lãi kép): số lệnh, thắng, tổng R (đã trừ phí), tiền với rủi ro cố định 10$/lệnh (1% của 1.000$)
exec(open('s41.py').read().split("for a,tr in T.items()")[0])
N={'xau':'Vàng','btc':'BTC','eth':'ETH','solusdt':'SOL','adausdt':'ADA'}
rows=[]
for k,nm in N.items():
    t=pd.DataFrame(T[k]); t=t[(t.t>='2020-01-01')&(t.t<'2026-11-13')]
    for y,g in t.groupby(t.t.dt.year):
        rows.append([nm,y,len(g),round(100*(g.R>0).mean()),round(g.R.sum(),1),round(g.R.max(),1)])
    rows.append([nm,'Tổng',len(t),round(100*(t.R>0).mean()),round(t.R.sum(),1),round(t.R.max(),1)])
df=pd.DataFrame(rows,columns=['Mã','Năm','Lệnh','Thắng %','Tổng R','Lệnh tốt nhất R']); df['Tiền (10$/lệnh)']=(df['Tổng R']*10).round()
df.to_csv('s48.csv',index=False); print(df.to_string(index=False))
