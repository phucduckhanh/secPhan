import glob,sys,pandas as pd
src=sys.argv[1]; out=sys.argv[2]
fs=sorted(glob.glob(src+'/XAUUSD/1m/*/*/*.csv'))
df=pd.concat((pd.read_csv(f,usecols=['timestamp','open','high','low','close','volume']) for f in fs),ignore_index=True)
df['t']=pd.to_datetime(df.timestamp,unit='ms',utc=True)
df=df.drop_duplicates('t').set_index('t').sort_index()
print(len(df),df.index[0],df.index[-1])
for tf,name in [('15min','m15'),('1h','h1'),('4h','h4'),('1D','d1')]:
    r=df.resample(tf,label='left',closed='left').agg({'open':'first','high':'max','low':'min','close':'last','volume':'sum'}).dropna()
    r.to_pickle(f'{out}/{name}.pkl'); print(name,len(r))
