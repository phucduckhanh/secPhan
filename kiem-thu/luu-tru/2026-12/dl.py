import io,sys,time,zipfile,urllib.request,os
from concurrent.futures import ThreadPoolExecutor
import pandas as pd
syms=sys.argv[1:]
def fetch(s,y,m):
    url=f"https://data.binance.vision/data/spot/monthly/klines/{s}/15m/{s}-15m-{y}-{m:02d}.zip"
    for k in range(3):
        try: d=urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'research'}),timeout=45).read(); break
        except urllib.error.HTTPError as e:
            if e.code==404: return None
            time.sleep(1+k)
        except Exception: time.sleep(1+k)
    else: return None
    f=pd.read_csv(zipfile.ZipFile(io.BytesIO(d)).open(zipfile.ZipFile(io.BytesIO(d)).namelist()[0]),header=None,usecols=range(6))
    f.columns=['t','open','high','low','close','volume']; st=f.pop('t').astype('int64')
    f.index=pd.to_datetime(st,unit='us' if st.iloc[0]>1e14 else 'ms',utc=True); return f
for s in syms:
    jobs=[(s,y,m) for y in range(2019,2027) for m in range(1,13) if (2019,6)<=(y,m)<=(2026,11)]
    with ThreadPoolExecutor(8) as p: fr=[x for x in p.map(lambda j:fetch(*j),jobs) if x is not None]
    if not fr: print(s,'không có'); continue
    df=pd.concat(fr).sort_index(); df=df[~df.index.duplicated()]
    os.makedirs(f'/home/user/btdata/{s.lower()}',exist_ok=True); df.to_pickle(f'/home/user/btdata/{s.lower()}/m15.pkl')
    print(s,len(df),df.index[0].date(),df.index[-1].date(),flush=True)
