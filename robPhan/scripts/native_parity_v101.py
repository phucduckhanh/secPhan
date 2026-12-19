#!/usr/bin/env python3
"""Prepare and compare a read-only MT5 script exercising the EA's signal code.

Run the generated script in a local, isolated MT5 terminal. It never sends orders.
"""
import argparse
import csv
from datetime import datetime
import hashlib
import io
import json
import math
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "robPhan/nghien-cuu"), str(ROOT / "forPhan/scripts")]
from reference import bars45, directions
from audit_bar_aggregation import read_prices, PROFILES, OFFSETS, sha

EA = ROOT / "robPhan/kiem-thu/fixtures/robPhan-1.0.1.mq5"


def closed_prices(symbol):
    folder = ROOT / "du-lieu/binance"
    meta = json.loads((folder / f"{symbol}_45m.json").read_text())
    if (meta.get("feed") != "BINANCE_SPOT" or meta.get("symbol") != symbol
            or meta.get("source_interval") != "15m" or meta.get("lookahead") is not False):
        raise ValueError("Unexpected source metadata")
    cutoff = datetime.fromisoformat(meta["downloaded_at"]).timestamp() * 1000
    prices = read_prices(folder / f"{symbol}_45m_source_15m.csv")
    return sorted((t, p) for t, p in prices.items() if t + 900000 <= cutoff)[-1800:]

HEADER = """// © 2026 @phucduckhanh. Bảo lưu mọi quyền.
#property script_show_inputs
int ServerUtcOffsetMinutes=0;
int AtrLength=10;
double AtrFactor=3;
"""
TAIL = r"""
void OnStart()
{
   string names[]={"BTCUSDT","ETHUSDT"};
   int offsets[]={0,120,180,-300};
   for(int k=0;k<ArraySize(names);k++)
   {
      string name=names[k];
      AtrLength=(k==0 ? 10 : 14);
      AtrFactor=(k==0 ? 2.5 : 2.0);
      int f=FileOpen("phan_parity_"+name+".csv",FILE_READ|FILE_CSV|FILE_ANSI,',');
      if(f==INVALID_HANDLE) { Print("PARITY input error ",name," ",GetLastError()); return; }
      MqlRates raw[];
      int n=0;
      while(!FileIsEnding(f))
      {
         long t=(long)FileReadNumber(f);
         if(t<=0) break;
         MqlRates r;
         ZeroMemory(r);
         r.time=(datetime)t;
         r.open=FileReadNumber(f); r.high=FileReadNumber(f);
         r.low=FileReadNumber(f); r.close=FileReadNumber(f);
         ArrayResize(raw,n+1,2048); raw[n++]=r;
      }
      FileClose(f);
      int out=FileOpen("phan_parity_"+name+"_result.csv",FILE_WRITE|FILE_CSV|FILE_ANSI,',');
      if(out==INVALID_HANDLE) { Print("PARITY output error ",GetLastError()); return; }
      for(int z=0;z<ArraySize(offsets);z++)
      {
         ServerUtcOffsetMinutes=offsets[z];
         MqlRates shifted[], grouped[], prefix[];
         ArrayCopy(shifted,raw);
         for(int i=0;i<n;i++) shifted[i].time+=(datetime)(ServerUtcOffsetMinutes*60);
         int count=Build45(shifted,grouped);
         for(int i=AtrLength+49;i<count;i++)
         {
            ArrayResize(prefix,i+1);
            ArrayCopy(prefix,grouped,0,0,i+1);
            int prev=0, dir=0;
            double line=0;
            if(!Directions(prefix,AtrLength,AtrFactor,prev,dir,line)) continue;
            FileWrite(out,ServerUtcOffsetMinutes,(long)grouped[i].time-ServerUtcOffsetMinutes*60,
                      DoubleToString(grouped[i].open,10),DoubleToString(grouped[i].high,10),
                      DoubleToString(grouped[i].low,10),DoubleToString(grouped[i].close,10),
                      prev,dir,DoubleToString(line,10));
         }
      }
      FileClose(out);
      Print("PARITY completed ",name," M15=",n);
   }
}
"""


def generated_source():
    source = EA.read_text()
    start, end = source.index("// Build complete UTC-aligned"), source.index("double Drawdown()")
    return HEADER + source[start:end] + TAIL


def input_csv(symbol):
    stream = io.StringIO(newline="")
    writer = csv.writer(stream, lineterminator="\n")
    for t, prices in closed_prices(symbol):
        if t % 900000:
            raise ValueError("Unaligned M15 timestamp")
        writer.writerow((t // 1000, *prices))
    return stream.getvalue()


def prepare(directory):
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "PhanParity.mq5").write_text(generated_source())
    for symbol in PROFILES:
        (directory / f"phan_parity_{symbol}.csv").write_text(input_csv(symbol))
    (directory / "source_sha256.txt").write_text(sha(EA) + "\n")
    print("Prepared native script and local inputs in", directory)


def compare(directory):
    if (directory / "source_sha256.txt").read_text().strip() != sha(EA):
        raise ValueError("EA changed after native preparation")
    if (directory / "PhanParity.mq5").read_text() != generated_source():
        raise ValueError("Generated MQL differs from current EA and harness")
    results = []
    for symbol, profile in PROFILES.items():
        if (directory / f"phan_parity_{symbol}.csv").read_text() != input_csv(symbol):
            raise ValueError("Native input differs from current source: " + symbol)
        rows = [(t//1000, *p) for t, p in closed_prices(symbol)]
        expected = {}
        for offset in OFFSETS:
            shifted = [(t+offset*60, *p) for t, *p in rows]
            grouped = bars45(shifted, offset)
            states = directions(grouped, *profile)
            for i in range(sum(profile[:1])+49, len(grouped)):
                bar = grouped[i]
                expected[(offset, bar[0]-offset*60)] = (bar[1:], states[i-1][0], *states[i])
        seen, mismatches = set(), 0
        path = directory / f"phan_parity_{symbol}_result.csv"
        with path.open(newline="") as f:
            for row in csv.reader(f):
                if len(row) != 9:
                    raise ValueError("Invalid native output")
                key = int(row[0]), int(row[1])
                if key in seen or key not in expected:
                    raise ValueError("Unexpected native bar")
                seen.add(key)
                prices, prev, direction, line = expected[key]
                actual = tuple(map(float, row[2:6]))
                actual_line = float(row[8])
                if not all(math.isfinite(v) for v in (*actual, actual_line)):
                    raise ValueError("Non-finite native output")
                if (any(abs(a-b)>1e-7 for a,b in zip(actual,prices))
                        or int(row[6]) != prev or int(row[7]) != direction
                        or abs(actual_line-line)>1e-7):
                    mismatches += 1
        results.append(dict(symbol=symbol, expected=len(expected), observed=len(seen),
                            missing=len(expected)-len(seen), mismatches=mismatches,
                            output_sha256=sha(path)))
    return dict(scope="native_mql_core_vs_python_reference", ea_sha256=sha(EA),
                script_sha256=sha(Path(__file__)), generated_mql_sha256=sha(directory / "PhanParity.mq5"),
                input_rows_limit=1800, csv_hash_encoding="Git LF normalized",
                input_sha256={s: sha(directory / f"phan_parity_{s}.csv") for s in PROFILES},
                results=results, passed=all(r["expected"]>0 and r["missing"]==0
                                            and r["mismatches"]==0 for r in results),
                limits=["Extracted EA bar and Supertrend functions only",
                        "Local Binance OHLC, fixed server offsets, no broker execution",
                        "Strategy Tester orders, costs and session changes remain unverified"])


def main():
    p = argparse.ArgumentParser()
    p.add_argument("action", choices=("prepare", "compare"))
    p.add_argument("directory", type=Path)
    p.add_argument("--out", type=Path)
    a = p.parse_args()
    if a.action == "prepare":
        prepare(a.directory)
    else:
        if not a.out:
            p.error("--out is required")
        report = compare(a.directory)
        a.out.write_text(json.dumps(report, indent=2, allow_nan=False) + "\n")
        if not report["passed"]:
            raise SystemExit(1)


if __name__ == "__main__":
    main()
