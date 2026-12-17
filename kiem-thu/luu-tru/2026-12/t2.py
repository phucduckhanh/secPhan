from strat import *
m15,h1,h4,d1=load('m15'),load('h1'),load('h4'),load('d1')
print('--- chi phí 0 (để xem lợi thế gốc)')
for name,df,ht in [('M15',m15,h1),('H1',h1,h4)]:
    sig,sld=secphan(df,ht); print(split(run(df,sig,sld,cost=0),'secPhan '+name+' cost0'))
print('--- secPhan H4: các biến thể')
sig,sld=secphan(h4,d1)
for lab,kw in [('4TP gốc',{}),('1 TP 2R',dict(mode='fixed',tgt=2)),('1 TP 3R',dict(mode='fixed',tgt=3)),('trail 3ATR',dict(mode='trail',trailatr=3)),('trail 2ATR',dict(mode='trail',trailatr=2))]:
    print(split(run(h4,sig,sld,**kw),'H4 '+lab))
t=run(h4,sig,sld); print(peryear(t))
print('--- D1')
sig,sld=secphan(d1,d1.resample('W').agg({'open':'first','high':'max','low':'min','close':'last','volume':'sum'}).dropna())
print(split(run(d1,sig,sld),'secPhan D1'))
