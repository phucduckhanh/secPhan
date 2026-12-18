#!/usr/bin/env python3
"""Comparison (secPhan 2.1.1 vs forPhan 1.0.0) and walk-forward receipts on raw Binance OHLC.

Pre-registered before any result was looked at (18/12/2026):
- Costs per side: 0, 12 bps (Binance spot taker 10 bps + 2 bps slippage, base case), 25 bps (stress).
- Strong move: close ± 3×ATR14 reached within 16 bars (12h at 45m); captured when the
  position holds that direction at the start bar or within 4 bars.
- Walk-forward selection on the training window only: highest net profit factor at the
  base cost with ≥ 30 trades; ST grid = TV round 9 grid (ATR 7/10/14/20 × factor
  1.5/2/2.5/3/3.5/4/5). Fixed split IS 2023–2024, validation 2025, OOS 2026-01..06
  (before the TradingView window used to pick the profiles), 2026-07..12 reported as "seen".
  Rolling: train 12 months, test 3 months, step 3 months.

Outputs are MEASURED receipts; they do not decide the release by themselves.
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "nghien-cuu"))
import forphan_core_engine as E  # noqa: E402
from forphan_dataset import DatasetSpec, SignalRecord, compare_signals  # noqa: E402

COSTS = {"0": 0.0, "base_12bps": 12.0, "stress_25bps": 25.0}
BASE = 12.0
GRID = [(n, f) for n in (7, 10, 14, 20) for f in (1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 5.0)]
SIDES = {"hai_chieu": "Cả hai", "chi_mua": "Chỉ BUY"}


def ms(y, m, d=1):
    return int(datetime(y, m, d, tzinfo=timezone.utc).timestamp() * 1000)


def add_months(y, m, k):
    t = y * 12 + (m - 1) + k
    return t // 12, t % 12 + 1


def window(b: E.Bars, start: int, end: int, warmup: int = 250):
    """Slice with warm-up bars before ``start``; returns (bars, first_eval_index)."""
    i0 = next((i for i, t in enumerate(b.time) if t >= start), len(b))
    i1 = next((i for i, t in enumerate(b.time) if t >= end), len(b))
    w0 = max(0, i0 - warmup)
    return b.slice(w0, i1), i0 - w0


def eval_run(b, first, n, f, cost, side="Cả hai", adds=False, mode="Cân bằng"):
    run = E.run_engine(b, n, f, mode=mode, side=side, advisory=adds)
    trades = [t for t in run.trades if t.entry_i >= first]
    return E.metrics(E.trade_returns(trades, cost, with_adds=adds)), run


def pick(b, first, cost=BASE, side="Cả hai"):
    best = None
    for n, f in GRID:
        m, _ = eval_run(b, first, n, f, cost, side)
        pf = m["profit_factor"] if m["profit_factor"] is not None else 99.0
        if m["trades"] >= 30 and (best is None or pf > best[0]):
            best = (pf, n, f)
    return best


def git_commit():
    try:
        return subprocess.check_output(["git", "-C", str(ROOT), "rev-parse", "--short", "HEAD"], text=True).strip()
    except Exception:  # noqa: BLE001
        return "unknown"


def comparison(datasets: dict) -> dict:
    out = {}
    for sym, (b, label) in datasets.items():
        n, f = E.profile_for("BINANCE", sym, "45")
        spec = DatasetSpec("BINANCE_SPOT", sym, "45m", str(b.time[0]), str(b.time[-1]), 250, 10.0, 2.0)
        sec = E.run_engine(b, n, f)
        res = {"dataset": label, "bars": len(b), "supertrend": f"{n}/{f}", "modes": {}}
        recs = lambda run, v: [SignalRecord(v, "python-port", spec, str(k), e.kind, e.direction, e.i, e.price)
                               for k, e in enumerate(run.events) if e.kind == "CONFIRMED_ENTRY"]
        moves = E.strong_moves(b, sec.atr14)
        for mode in E.MODES:
            fp = E.run_engine(b, n, f, mode=mode, advisory=True)
            counts = {}
            for e in fp.events:
                counts[e.kind] = counts.get(e.kind, 0) + 1
            res["modes"][mode] = {
                "confirmed_signal_match": compare_signals(recs(sec, "secPhan 2.1.1"), recs(fp, "forPhan 1.0.0"), 0),
                "advisory_events": {k: v for k, v in counts.items() if not k.startswith("CONFIRMED")},
                "re_entry_on_confirmed_flip_bar": sum(1 for e in fp.events if e.kind == "RE_ENTRY"
                                                       and any(x.kind == "CONFIRMED_ENTRY" and x.i == e.i for x in fp.events)),
            }
        for side_key, side in SIDES.items():
            sec_s = E.run_engine(b, n, f, side=side)
            block = {}
            for ck, c in COSTS.items():
                row = {"secPhan_2.1.1": E.metrics(E.trade_returns(sec_s.trades, c)),
                       "forPhan_1.0.0_mac_dinh": E.metrics(E.trade_returns(E.run_engine(b, n, f, side=side).trades, c))}
                for mode in E.MODES:
                    fp = E.run_engine(b, n, f, mode=mode, side=side, advisory=True)
                    row[f"forPhan_them_1_lot_khi_tiep_dien_{mode}"] = E.metrics(E.trade_returns(fp.trades, c, with_adds=True))
                block[ck] = row
            res[side_key] = block
            res[side_key]["strong_move"] = E.strong_move_capture(E.position_series(len(b), sec_s.trades), moves)
        out[sym] = res
    return out


def walk_forward(datasets: dict) -> dict:
    out = {}
    for sym, (b, label) in datasets.items():
        dn, df = E.profile_for("BINANCE", sym, "45")
        res = {"dataset": label, "forPhan_default": f"{dn}/{df}"}
        segs = {"in_sample_2023_2024": (ms(2023, 1), ms(2025, 1)), "validation_2025": (ms(2025, 1), ms(2026, 1)),
                "out_of_sample_2026H1": (ms(2026, 1), ms(2026, 7)), "da_xem_2026H2": (ms(2026, 7), ms(2027, 1))}
        is_b, is_first = window(b, *segs["in_sample_2023_2024"])
        chosen = pick(is_b, is_first)
        modes_is = {}
        for mode in E.MODES:
            m, _ = eval_run(is_b, is_first, chosen[1], chosen[2], BASE, adds=True, mode=mode)
            modes_is[mode] = m
        core_is, _ = eval_run(is_b, is_first, chosen[1], chosen[2], BASE)
        cand = {"khong_them": core_is, **modes_is}
        best_mode = max(cand, key=lambda k: (cand[k]["profit_factor"] or 0) if cand[k]["trades"] >= 30 else -1)
        res["fixed_split"] = {"chon_tren_in_sample": {"supertrend": f"{chosen[1]}/{chosen[2]}", "pf_in_sample": chosen[0],
                                                       "che_do_tiep_dien": best_mode}, "segments": {}}
        for name, (s, e) in segs.items():
            wb, first = window(b, s, e)
            row = {}
            for ck, c in COSTS.items():
                row[ck] = {
                    "forPhan_mac_dinh": eval_run(wb, first, dn, df, c)[0],
                    "co_so_10_3": eval_run(wb, first, 10, 3.0, c)[0],
                    "chon_tren_IS": eval_run(wb, first, chosen[1], chosen[2], c,
                                             adds=best_mode != "khong_them",
                                             mode=best_mode if best_mode != "khong_them" else "Cân bằng")[0],
                    "forPhan_mac_dinh_chi_mua": eval_run(wb, first, dn, df, c, side="Chỉ BUY")[0],
                }
            res["fixed_split"]["segments"][name] = row
        folds = []
        y, m = 2024, 1
        while ms(y, m) < b.time[-1]:
            ty, tm = add_months(y, m, -12)
            ey, em = add_months(y, m, 3)
            tr_b, tr_first = window(b, ms(ty, tm), ms(y, m))
            ch = pick(tr_b, tr_first)
            te_b, te_first = window(b, ms(y, m), ms(ey, em))
            folds.append({"test": f"{y}-{m:02d}..{ey}-{em:02d}", "chon": f"{ch[1]}/{ch[2]}",
                          "chon_oos": eval_run(te_b, te_first, ch[1], ch[2], BASE)[0],
                          "forPhan_mac_dinh_oos": eval_run(te_b, te_first, dn, df, BASE)[0],
                          "co_so_10_3_oos": eval_run(te_b, te_first, 10, 3.0, BASE)[0]})
            y, m = ey, em
        def stitch(key):
            eq, pos, total = 1.0, 0, 0
            for fo in folds:
                eq *= 1 + fo[key]["net_return_pct"] / 100
                pos += fo[key]["net_return_pct"] > 0
                total += fo[key]["trades"]
            return {"net_return_pct": round((eq - 1) * 100, 2), "folds_positive": f"{pos}/{len(folds)}", "trades": total}
        res["rolling"] = {"train_months": 12, "test_months": 3, "cost_bps_per_side": BASE, "folds": folds,
                          "stitched": {k: stitch(k) for k in ("chon_oos", "forPhan_mac_dinh_oos", "co_so_10_3_oos")}}
        out[sym] = res
    return out


def comparison_verdict(comp: dict) -> dict:
    same = all(m["confirmed_signal_match"]["matched"] == m["confirmed_signal_match"]["baseline_signals"]
               and m["confirmed_signal_match"]["candidate_added"] == 0
               for ds in ("gate_dataset", "long_dataset") for r in comp[ds].values() for m in r["modes"].values())
    better = {}
    for sym, r in comp["long_dataset"].items():
        row = r["hai_chieu"]["base_12bps"]
        base_pf = row["secPhan_2.1.1"]["profit_factor"] or 0
        better[sym] = [k for k, v in row.items() if k.startswith("forPhan_them") and (v["profit_factor"] or 0) > base_pf
                       and v["max_drawdown_pct"] <= row["secPhan_2.1.1"]["max_drawdown_pct"]]
    return {"duong_xac_nhan_trung_secPhan": same, "bien_the_tiep_dien_vuot_secPhan_sau_phi_ca_PF_va_DD": better,
            "ket_luan": "forPhan 1.0.0 = secPhan 2.1.1 ở BUY/SELL/thoát trên BTC/ETH 45m; chưa có biến thể nào vượt đường cơ sở"
            if same and not any(better.values()) else "xem chi tiết"}


def walk_forward_verdict(wf: dict) -> dict:
    out = {}
    for sym, r in wf["results"].items():
        oos = r["fixed_split"]["segments"]["out_of_sample_2026H1"]["base_12bps"]["forPhan_mac_dinh"]
        st = r["rolling"]["stitched"]["forPhan_mac_dinh_oos"]
        out[sym] = {"oos_2026H1_pf": oos["profit_factor"], "oos_2026H1_net_pct": oos["net_return_pct"],
                    "rolling_net_pct": st["net_return_pct"], "rolling_folds_positive": st["folds_positive"],
                    "dat": bool(oos["profit_factor"] and oos["profit_factor"] > 1 and st["net_return_pct"] > 0)}
    out["ket_luan"] = "ĐẠT" if all(v["dat"] for v in out.values() if isinstance(v, dict)) else "KHÔNG ĐẠT: lỗ sau phí ngoài mẫu"
    return out


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--gate-dir", type=Path, default=ROOT.parent / "du-lieu" / "binance")
    p.add_argument("--long-dir", type=Path, required=True, help="45m CSV 2023–2026 built from data.binance.vision 15m")
    p.add_argument("--out-dir", type=Path, default=ROOT / "kiem-thu" / "nghien-cuu")
    a = p.parse_args()
    gate = {s: (E.load_bars(a.gate_dir / f"{s}_45m.csv"), f"du-lieu/binance/{s}_45m.csv") for s in ("BTCUSDT", "ETHUSDT")}
    long = {s: (E.load_bars(a.long_dir / f"{s}_45m_2023_2026.csv"), f"{s}_45m_2023_2026.csv (data.binance.vision 15m → 45m)")
            for s in ("BTCUSDT", "ETHUSDT")}
    meta = {"status": "MEASURED", "engine": "forphan_core_engine.py (Pine port, chưa đối chiếu CSV xuất từ TV)",
            "commit": git_commit(), "generated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "costs_bps_per_side": COSTS, "feed": "BINANCE_SPOT", "timeframe": "45m"}
    a.out_dir.mkdir(parents=True, exist_ok=True)
    comp = {**meta, "kind": "comparison", "gate_dataset": comparison(gate), "long_dataset": comparison(long)}
    comp["verdict"] = comparison_verdict(comp)
    (a.out_dir / "forphan-comparison-btc-eth-45m.json").write_text(json.dumps(comp, indent=1, ensure_ascii=False) + "\n")
    wf = {**meta, "kind": "walk-forward", "grid": [f"{n}/{f}" for n, f in GRID], "results": walk_forward(long)}
    wf["verdict"] = walk_forward_verdict(wf)
    (a.out_dir / "forphan-walk-forward-btc-eth-45m.json").write_text(json.dumps(wf, indent=1, ensure_ascii=False) + "\n")
    print("ok")


if __name__ == "__main__":
    main()
