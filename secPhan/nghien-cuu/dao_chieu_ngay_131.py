"""Prospective daily BUY signal diagnostics; existing VN files only.

No intraday fetch, execution model or full secPhan strategy emulation.
Candidates fixed before looking at this run; 70/15/15 chronological split.
"""
import argparse
import hashlib
import json
from pathlib import Path
import numpy as np
import pandas as pd
from chi_bao import atr, ema, rma, supertrend
ROOT = Path(__file__).resolve().parents[1]
SECTORS = {
    'ACB':'banks','CTG':'banks','EIB':'banks','MBB':'banks','SHB':'banks','STB':'banks','VCB':'banks',
    'HCM':'brokers','SSI':'brokers','VIX':'brokers','VND':'brokers',
    'DXG':'property','KBC':'property','KDH':'property','VPL':'property',
    'FPT':'technology','HPG':'steel','PVD':'energy','DPM':'fertilizer','GMD':'logistics',
    'HAG':'agriculture','SBT':'agriculture','MSN':'consumer','VNM':'consumer','REE':'utilities','BVH':'insurance'
}

def candidates(d):
    c=d.close; prev=c.shift(); out={}
    for factor in (2.,3.,4.):
        direction,_=supertrend(d,10,factor)
        out['ST10_'+str(int(factor))]=(direction==1)&(direction.shift()==-1)
    delta=c.diff(); gain=rma(delta.clip(lower=0),14); loss=rma((-delta).clip(lower=0),14)
    rs=100-100/(1+gain/loss.replace(0,np.nan))
    rs=rs.mask((loss==0)&(gain>0),100).mask((loss==0)&(gain==0),50)
    out['RSI14_recover30']=(rs>30)&(rs.shift()<=30)
    ap=(d.high+d.low+c)/3; esa=ema(ap,10); dev=ema((ap-esa).abs(),10)
    wt=ema((ap-esa)/(0.015*dev.replace(0,np.nan)),21); slow=wt.rolling(4).mean()
    out['WT10_21_recover']=(wt>slow)&(wt.shift()<=slow.shift())&(wt<-53)
    # Bullish engulfing after a causal 5-session decline; no future pivot.
    out['candle_engulf']=(c>d.open)&(prev<d.open.shift())&(d.open<=prev)&(c>=d.open.shift())&(prev<c.shift(6))
    e=ema(c,20)
    out['EMA20_cross']=(c>e)&(prev<=e.shift())
    return out

def summarize(d, mask, fold, av):
    c=d.close.to_numpy(); high=d.high.to_numpy(); low=d.low.to_numpy()
    rec=[]; last=-100
    for i in np.flatnonzero(mask.fillna(False).to_numpy()):
        if i<200 or i+20>=len(d) or fold[i]!=fold[i+20] or i-last<5 or not av[i]>0:
            continue
        last=i
        future=high[i+1:i+21]; adverse=low[i+1:i+21]
        up=np.flatnonzero(future>=c[i]+av[i]); dn=np.flatnonzero(adverse<=c[i]-av[i])
        ambiguous=len(up)>0 and len(dn)>0 and dn[0]==up[0]
        # Entry is signal close; entry bar high/low excluded.
        rec.append({'fold':fold[i], 'right5':float(c[i+5]>c[i]),'right10':float(c[i+10]>c[i]),
                    'right20':float(c[i+20]>c[i]),'move10_atr':(c[i+10]-c[i])/av[i],
                    'mfe20_atr':max(0.,float(future.max()-c[i]))/av[i],
                    'mae20_atr':max(0.,float(c[i]-adverse.min()))/av[i],
                    'adverse_first_1atr':np.nan if ambiguous else float(len(dn)>0 and (len(up)==0 or dn[0]<up[0])),
                    'ambiguous_first_1atr':float(ambiguous),
                    'trailing20_low_age':19-int(np.argmin(low[i-19:i+1]))})
    result=[]
    for name in ['train','validation','holdout']:
        part=[r for r in rec if r['fold']==name]
        row={'fold':name,'signals':len(part)}
        for key in ['right5','right10','right20','move10_atr','mfe20_atr','mae20_atr','adverse_first_1atr','ambiguous_first_1atr','trailing20_low_age']:
            vals=[r[key] for r in part if np.isfinite(r[key])]
            row[key]=float(np.mean(vals)) if vals else np.nan
        result.append(row)
    return result

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--output',type=Path,required=True);args=ap.parse_args()
    args.output.mkdir(parents=True,exist_ok=True);rows=[];inputs=[]
    for symbol in sorted(SECTORS):
        path=ROOT.parent/'du-lieu/vn/ngay'/(symbol+'.parquet')
        d=pd.read_parquet(path).sort_index();d=d[~d.index.duplicated()]
        valid=(d[['open','high','low','close']]>0).all(axis=1)&(d.high>=d[['open','close','low']].max(axis=1))&(d.low<=d[['open','close']].min(axis=1))
        bad=d.loc[~valid]
        # Do not repair source or silently clamp the candle. Restart after the
        # last invalid row, warm up again, and disclose lost coverage.
        original_rows=len(d)
        if len(bad): d=d.loc[d.index>bad.index[-1]]
        if len(d)<600:
            inputs.append({'symbol':symbol,'excluded':'Fewer than600 valid consecutive rows after last invalid OHLC','original_rows':original_rows,'invalid_rows':len(bad),'last_invalid':str(bad.index[-1]) if len(bad) else None})
            continue
        n=len(d); a=int(n*.70); b=int(n*.85)
        fold=np.where(np.arange(n)<a,'train',np.where(np.arange(n)<b,'validation','holdout'))
        av=atr(d).to_numpy()
        inputs.append({'symbol':symbol,'sector':SECTORS[symbol],'rows':n,'original_rows':original_rows,'invalid_rows':len(bad),'last_invalid':str(bad.index[-1]) if len(bad) else None,'first':str(d.index[0]),'last':str(d.index[-1]),'validation_start':str(d.index[a]),'holdout_start':str(d.index[b]),'sha256':hashlib.sha256(path.read_bytes()).hexdigest()})
        cand=candidates(d);cand['every_5_sessions']=pd.Series(np.arange(n)%5==0,index=d.index)
        for name,mask in cand.items():
            for r in summarize(d,mask,fold,av): rows.append({'symbol':symbol,'sector':SECTORS[symbol],'candidate':name,**r})
    detail=pd.DataFrame(rows);detail.to_csv(args.output/'daily-symbols.csv',index=False)
    metrics=['right5','right10','right20','move10_atr','mfe20_atr','mae20_atr','adverse_first_1atr','ambiguous_first_1atr','trailing20_low_age']
    present=detail[detail.signals>0]
    summary=present.groupby(['candidate','fold'])[metrics].mean()
    summary['symbols']=present.groupby(['candidate','fold']).symbol.nunique()
    summary['signals']=detail.groupby(['candidate','fold']).signals.sum()
    summary.reset_index().to_csv(args.output/'daily-summary.csv',index=False)
    sector=present.groupby(['sector','candidate','fold'])[metrics].mean()
    sector['symbols']=present.groupby(['sector','candidate','fold']).symbol.nunique()
    sector['signals']=detail.groupby(['sector','candidate','fold']).signals.sum()
    sector.reset_index().to_csv(args.output/'daily-sectors.csv',index=False)
    meta={'scope':'Audit of existing26 VN cash-stock daily files, eligible symbols shown in inputs; not a full secPhan backtest. Sector labels manually assigned for research, not authoritative classification.',
          'quality_policy':'Positive OHLC and low<=min(open,close)<=max(open,close)<=high. Use only continuous valid suffix after last invalid row; exclude symbols with fewer than600 remaining rows; no raw data changed.',
          'split':'70/15/15 chronological per symbol, horizon20 must stay within fold; min200 warmup; 5-session cooldown per candidate',
          'weights':'Equal weight symbol means; sample counts differ by candidate. No winner automatically deployed.',
          'limitations':['Survivorship, unverified corporate-action adjustments and data source quality','Overlapping20-session outcomes remain correlated','adverse_first_1atr counts same daily bar touching both levels as ambiguous, not as known intrabar order','trailing20_low_age is past-only descriptive, not delay from a future-confirmed bottom','No lower-timeframe data requested; daily results cannot establish 1m timing advantage','No execution, fees, slippage, settlement or monetary profit simulation'],
          'inputs':inputs}
    (args.output/'daily-scope.json').write_text(json.dumps(meta,indent=2)+'\n')
    print(summary.xs('holdout',level='fold').round(4).to_string())
if __name__=='__main__':main()
