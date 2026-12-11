import numpy as np,pandas as pd
from lib2 import *
from s1 import supertrend
def J(asset,tf,m=3,de=50,stop=3,**kw):
    df=load(asset,tf); d1=load(asset,'d1')
    if asset=='btc': df=df[df.index>='2018-06-01']
    fl=np.sign(supertrend(df,10,m).diff().fillna(0)).values
    dU=htf(df,d1,(d1.close>ema(d1.close,de)).astype(float))>0.5
    dD=htf(df,d1,(d1.close<ema(d1.close,de)).astype(float))>0.5
    s=np.where((fl==1)&dU,1,np.where((fl==-1)&dD,-1,0))
    return bt(df,asset,s,stop_atr=stop,exit_sig=fl,**kw),df
for asset in ['xau','btc']:
  for tf in ['h1','h4']:
    print('=====',asset,tf)
    for lab,kw in [('base m3',{}),('m2.5',dict(m=2.5)),('cost x2',dict(costx=2)),('stop 2',dict(stop=2)),('stop 4',dict(stop=4)),
                   ('half@1R+BE',dict(part=(1,0.5))),('half@1.5R+BE',dict(part=(1.5,0.5))),('BE@1R',dict(be_r=1))]:
        t,df=J(asset,tf,**kw); print(sp(t,lab))
        if lab=='base m3':
            inm=t.bars.sum()/len(df); print('   thời gian có lệnh %.0f%%'%(100*inm),' theo năm',py(t)); print('   MUA',st(t[t.d==1]),'\n   BÁN',st(t[t.d==-1]))
            print('   lệnh lỗ: TB %.2fR; lệnh lời: TB %.2fR; chuỗi thua dài nhất %d'%(t.R[t.R<0].mean(),t.R[t.R>0].mean(),max(len(x) for x in ''.join('L' if r<0 else 'W' for r in t.R).split('W'))))
