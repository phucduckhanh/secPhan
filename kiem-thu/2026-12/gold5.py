import glob,pandas as pd
fs=sorted(glob.glob('/home/user/parshant65-lang/gold-xauusd-1m-2020-2025-historical-data/XAUUSD/1m/*/*/*.csv'))
d=pd.concat([pd.read_csv(f,usecols=['timestamp','open','high','low','close','volume']) for f in fs])
d.index=pd.to_datetime(d.pop('timestamp'),unit='ms',utc=True); d=d[~d.index.duplicated()].sort_index()
m5=d.resample('5min').agg({'open':'first','high':'max','low':'min','close':'last','volume':'sum'}).dropna()
import os; os.makedirs('/home/user/btdata/xau5',exist_ok=True); m5.to_pickle('/home/user/btdata/xau5/m5.pkl'); print(len(m5),m5.index[0],m5.index[-1])
