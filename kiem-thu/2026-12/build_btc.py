import sys,pandas as pd
src=sys.argv[1]; out=sys.argv[2]
a=pd.read_csv(src+'/data/historical/btcusd_bitstamp_1min_2012-2025.csv.gz')
b=pd.read_csv(src+'/data/updates/btcusd_bitstamp_1min_latest.csv')
df=pd.concat([a,b]); df=df[df.timestamp>=1514764800]
df['t']=pd.to_datetime(df.timestamp,unit='s',utc=True)
df=df.drop_duplicates('t').set_index('t').sort_index()
print(len(df),df.index[0],df.index[-1])
for tf,name in [('15min','m15'),('1h','h1'),('4h','h4'),('1D','d1')]:
    r=df.resample(tf,label='left',closed='left').agg({'open':'first','high':'max','low':'min','close':'last','volume':'sum'}).dropna()
    r.to_pickle(f'{out}/{name}.pkl'); print(name,len(r))
