"""Illustrative sizing research. Broker calculations must come from MT5."""
import argparse
import json
import math
from pathlib import Path


def size_lots(risk_budget, loss_per_lot, cost_per_lot, margin_budget, margin_per_lot,
              minimum, maximum, step):
    values = (risk_budget, loss_per_lot, cost_per_lot, margin_budget, margin_per_lot,
              minimum, maximum, step)
    if not all(math.isfinite(v) for v in values):
        return 0.0
    if (min(risk_budget, loss_per_lot, margin_budget, margin_per_lot, minimum, step) <= 0
            or cost_per_lot < 0 or maximum < minimum):
        return 0.0
    cap = min(risk_budget / (loss_per_lot + cost_per_lot),
              margin_budget / margin_per_lot, maximum)
    lots = math.floor(cap / step + 1e-10) * step
    return round(lots, 8) if lots >= minimum - 1e-10 else 0.0


def scenario(leverage, stop_pct, risk_pct, count, cost_bps=0):
    # Hypothetical homogeneous contracts and account currency, not Exness quotes.
    equity, notional_per_lot = 10000.0, 10000.0
    risk_used = margin_used = 0.0
    positions = []
    for _ in range(count):
        risk_budget = min(equity*risk_pct/100, equity*.04-risk_used)
        margin_budget = equity*.20-margin_used
        loss = notional_per_lot*stop_pct/100
        cost = notional_per_lot*cost_bps/10000
        margin = notional_per_lot/leverage
        lots = size_lots(risk_budget, loss, cost, margin_budget, margin, .01, 100, .01)
        if not lots:
            break
        risk_used += lots*(loss+cost)
        margin_used += lots*margin
        positions.append(lots)
    return dict(leverage=leverage, stop_pct=stop_pct, risk_pct=risk_pct,
                requested=count, cost_bps=cost_bps, opened=len(positions),
                lots=positions, risk_pct_total=risk_used/equity*100,
                margin_pct_total=margin_used/equity*100)


def report():
    rows = [scenario(lev, stop, risk, count, cost)
            for lev in (100, 50, 20) for stop in (.25, 1, 2, 4)
            for risk in (.25, .5, 1) for count in (1, 2, 4, 8, 12)
            for cost in (0, 10)]
    return dict(scope="illustrative_sizing_only", assumptions=dict(
        equity=10000, notional_per_lot=10000, min_lot=.01, lot_step=.01,
        max_open_risk_pct=4, max_margin_pct=20,
        limits="Synthetic linear margin and equal stops; no correlation, gaps or actual broker data"),
        results=rows)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--out", type=Path, required=True)
    args = p.parse_args()
    with args.out.open("x") as f:
        f.write(json.dumps(report(), ensure_ascii=False, indent=2, allow_nan=False) + "\n")
