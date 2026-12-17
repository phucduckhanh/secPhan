import sys,io,zipfile,urllib.request,pandas as pd,os
from concurrent.futures import ThreadPoolExecutor
syms=sys.argv[1:]
def get(s,y,m):
    u=f'https://data.binance.vision/data/spot/monthly/klines/{s}/15m/{s}-15m-{y}-{m:02d}.zip'
    try:
        b=urllib.request.urlopen(u,timeout=60).read()
    except Exception as e: return None
    z=zipfile.ZipFile(io.BytesIO(b)); d=pd.read_csv(z.open(z.namelist()[0]),header=None,usecols=[0,1,2,3,4,5])
    d.columns=['t','open','high','low','close','volume']; return d
for s in syms:
    jobs=[(s,y,m) for y in range(2018,2027) for m in range(1,13) if (y,m)<=(2026,11)]
    with ThreadPoolExecutor(8) as ex: parts=[p for p in ex.map(lambda a:get(*a),jobs) if p is not None]
    d=pd.concat(parts); t=d.t.astype('int64'); t=t.where(t<1e14,t//1000)
    d.index=pd.to_datetime(t,unit='ms',utc=True); d=d.drop(columns='t').sort_index(); d=d[~d.index.duplicated()]
    os.makedirs('/home/user/btdata/'+s.lower(),exist_ok=True); d.to_pickle('/home/user/btdata/'+s.lower()+'/m15.pkl')
    print(s,d.index[0],d.index[-1],len(d),flush=True)
