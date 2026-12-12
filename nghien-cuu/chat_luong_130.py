"""Technical baseline audit on EXISTING VN data; not a full Pine backtest.

No money, fees or trade execution model. Entries: ST BUY flip, close on opposite
flip, with next-bar extrema only. Fixed 70/30 date split; warmup 200 bars.
1m/5m/15m/45m, ST10 factors2/3/4, none automatically chosen as optimal.
"""
import argparse
import hashlib
import json
from pathlib import Path
import numpy as np
import pandas as pd
from chi_bao import supertrend, atr
ROOT=Path(__file__).resolve().parents[1]

def aggregate(d,minutes):
    x=d.copy(); idx=x.index; hm=idx.hour*60+idx.minute
    x['_t']=idx; x['_d']=idx.normalize(); x['_pm']=hm>=12*60
    anchor=np.where(hm>=12*60,13*60,9*60+15)
    x['_slot']=(hm-anchor)//minutes
    return x.groupby(['_d','_pm','_slot'],sort=True).agg(open=('open','first'),high=('high','max'),low=('low','min'),close=('close','last'),volume=('volume','sum'),stamp=('_t','last')).set_index('stamp')

def summarize(d,n,f,cut):
    dr,line=supertrend(d,n,f); av=atr(d).to_numpy(); direction=dr.to_numpy(); c=d.close.to_numpy(); h=d.high.to_numpy(); lo=d.low.to_numpy()
    sig=np.flatnonzero((direction==1)&(np.roll(direction,1)==-1)&(np.arange(len(d))>=200))
    down=np.flatnonzero((direction==-1)&(np.roll(direction,1)==1))
    result=[]
    for fold in ['train','holdout']:
        records=[]; trades=[]; baseline=[]
        in_fold=lambda t: (t<cut) if fold=='train' else (t>=cut)
        for i in range(200,len(d)-20):
            if in_fold(d.index[i]) and in_fold(d.index[i+20]): baseline.append(float(c[i+10]>c[i]))
        for i in sig:
            if i+20>=len(d) or not in_fold(d.index[i]) or not in_fold(d.index[i+20]) or not av[i]>0: continue
            future=down[down>i]; end=int(future[0]) if len(future) else None
            records.append(dict(right5=float(c[i+5]>c[i]),right10=float(c[i+10]>c[i]),right20=float(c[i+20]>c[i]),mfe20=max(0,float(h[i+1:i+21].max()-c[i]))/av[i],mae20=max(0,float(c[i]-lo[i+1:i+21].min()))/av[i],whipsaw5=float(end is not None and end-i<=5)))
            if end is not None and in_fold(d.index[end]):
                mfe=max(0,float(h[i+1:end+1].max()-c[i]))
                pct=(c[end]-c[i])/c[i]*100
                trades.append(dict(price_pct=float(pct),held_bars=end-i,capture=float(np.clip((c[end]-c[i])/mfe,-1,1)) if mfe>=.5*av[i] else np.nan))
        row={'fold':fold,'signals':len(records),'closed_trades':len(trades),'baseline10':float(np.mean(baseline)) if baseline else None}
        for name in ['right5','right10','right20','mfe20','mae20','whipsaw5']: row[name]=float(np.mean([r[name] for r in records])) if records else None
        for name in ['price_pct','held_bars','capture']:
            values=[r[name] for r in trades if np.isfinite(r[name])]
            row[name+'_median']=float(np.median(values)) if values else None
        result.append(row)
    return result

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--output',type=Path,required=True); args=ap.parse_args(); args.output.mkdir(parents=True,exist_ok=True)
    rows=[]; inputs=[]
    for path in sorted((ROOT/'du-lieu-vn/m1').glob('*.parquet')):
        d=pd.read_parquet(path).sort_index(); d=d[~d.index.duplicated()]
        # Do not bridge long holes. A >4-day gap starts a new independently warmed segment.
        segment=(d.index.to_series().diff()>pd.Timedelta(days=4)).cumsum().to_numpy()
        days=sorted(d.index.normalize().unique()); cut=days[int(.7*len(days))]
        inputs.append({'symbol':path.stem,'rows':len(d),'days':len(days),'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'cut':str(cut)})
        for minutes in [1,5,15,45]:
            for sid,part in d.groupby(segment):
                if len(part)<250: continue
                bars=aggregate(part,minutes)
                if len(bars)<230: continue
                for factor in [2.,3.,4.]:
                    for row in summarize(bars,10,factor,cut):
                        rows.append(dict(symbol=path.stem,minutes=minutes,factor=factor,segment=int(sid),**row))
    frame=pd.DataFrame(rows); frame.to_csv(args.output/'chat-luong-130-chi-tiet.csv',index=False)
    # Equal-weight symbols; no high-turnover stock dominates a group conclusion.
    metrics=['baseline10','right5','right10','right20','mfe20','mae20','whipsaw5','price_pct_median','held_bars_median','capture_median']
    summary=frame[frame.signals>0].groupby(['minutes','factor','fold'])[metrics].mean().reset_index()
    counts=frame.groupby(['minutes','factor','fold'])[['signals','closed_trades']].sum().reset_index()
    summary=summary.merge(counts,on=['minutes','factor','fold']); summary.to_csv(args.output/'chat-luong-130-tong-hop.csv',index=False)
    meta={'scope':'26 VN cash stocks only; existing data; ST BUY-only baseline; not full secPhan Pine/TP/MTF/1m-mode execution parity','split':'70% observation dates train / last30% holdout for each symbol, no candidate selected automatically','warmup':200,'long_gap_reset_days':4,'aggregation':'session anchored 09:15/13:00; stamp=last observed minute, not proof of identical TradingView bars','weights':'equal weight available symbol/segment rows; examine detailed counts before comparing','limitations':['No realistic fills/fees/slippage/settlement/sell rights','Survivorship and adjustment/source quality not independently certified','Fixed holdout has been viewed; later tuning needs a fresh untouched period','Incomplete minute sessions and gaps remain; study does not certify any default as optimal'], 'inputs':inputs}
    (args.output/'chat-luong-130-pham-vi.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2)+'\n')
    print(summary.to_string(index=False))
if __name__=='__main__': main()
