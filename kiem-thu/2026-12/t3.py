from alt import *
m15,h1,h4,d1=load('m15'),load('h1'),load('h4'),load('d1')
print('=== Quét SL đảo chiều (sweep)')
for name,df,ht in [('M15',m15,h4),('H1',h1,h4),('H4',h4,d1)]:
  for N in (20,50):
    for tr in (True,False):
      sig,sld=sweep(df,ht,N=N,trend=tr)
      for lab,kw in [('2R',dict(mode='fixed',tgt=2)),('4TP',{})]:
        print(split(run(df,sig,sld,**kw),f'sweep {name} N{N} {"xh" if tr else "0xh"} {lab}'))
print('=== Donchian breakout + trail')
for name,df,ht in [('H1',h1,h4),('H4',h4,d1),('D1',d1,None)]:
  for N in (20,55):
    for ta_ in (2,3):
      sig,sld=donch(df,N=N,htf=ht)
      print(split(run(df,sig,sld,mode='trail',trailatr=ta_),f'donch {name} N{N} tr{ta_}'))
