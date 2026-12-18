"""Validate reviewed, paired OOS evidence before promoting the Pine default."""
import math

from forphan_research_catalog import CRITERIA, can_promote

MODES = ("Bắt nhịp mạnh", "Cân bằng", "Bảo toàn")
FLAGS = ("exact_feed", "native_parity", "raw_ohlc", "costs_recorded",
         "untouched_oos", "reviewed")


def finite(value):
    return type(value) in (int, float) and math.isfinite(value)


def valid_metrics(metrics):
    if not isinstance(metrics, dict):
        return False
    keys = ("trades", "expectancy_r", "pf", "drawdown_r", "precision", "recall")
    if not all(finite(metrics.get(k)) for k in keys):
        return False
    return (type(metrics["trades"]) is int and metrics["trades"] > 0
            and metrics["pf"] >= 0 and metrics["drawdown_r"] >= 0
            and all(0 <= metrics[k] <= 1 for k in ("precision", "recall")))


def valid_folds(row):
    """Check disjoint OOS windows and consistency with reported pooled returns."""
    folds = row.get("folds")
    if not isinstance(folds, list) or len(folds) < 3:
        return False
    previous_end = -1
    for fold in folds:
        if not isinstance(fold, dict):
            return False
        bounds = fold.get("oos")
        if (not isinstance(bounds, list) or len(bounds) != 2
                or not all(type(v) is int for v in bounds)
                or not 0 <= bounds[0] < bounds[1] or bounds[0] < previous_end):
            return False
        previous_end = bounds[1]
        if not all(valid_metrics(fold.get(engine)) for engine in ("secPhan", "forPhan")):
            return False
    for engine in ("secPhan", "forPhan"):
        total = row.get(engine)
        if not valid_metrics(total):
            return False
        n = sum(f[engine]["trades"] for f in folds)
        expectancy = sum(f[engine]["trades"] * f[engine]["expectancy_r"] for f in folds) / n
        if (total["trades"] != n
                or not math.isclose(total["expectancy_r"], expectancy, rel_tol=1e-8, abs_tol=1e-8)
                or total["drawdown_r"] + 1e-8 < max(f[engine]["drawdown_r"] for f in folds)):
            return False
    return True


def promotion_status(proof, symbols, default_mode):
    """Evaluate the current Pine default across the exact release scope."""
    reasons = []
    if default_mode not in MODES or proof.get("selected_mode") != default_mode:
        reasons.append("selected_mode_mismatch")
    if (proof.get("source") != "PINE" or proof.get("proxy") is not False
            or not all(proof.get(k) is True for k in FLAGS)):
        reasons.append("missing_reviewed_native_oos_evidence")
    if not symbols:
        reasons.append("empty_scope")
    for symbol in symbols:
        row = proof.get("results", {}).get(symbol, {}).get(default_mode, {})
        if row.get("untouched_oos") is not True or not valid_folds(row):
            reasons.append(symbol + ":invalid_oos_folds")
            continue
        sec, candidate = row["secPhan"], row["forPhan"]
        minimum = CRITERIA["minimum_oos_trades"]
        if sec["trades"] < minimum or candidate["trades"] < minimum or candidate["pf"] <= 1:
            reasons.append(symbol + ":insufficient_trades_or_profit_factor")
            continue
        evidence = {k: True for k in FLAGS}
        evidence.update(oos_trades=candidate["trades"], oos_folds=len(row["folds"]),
                        expectancy=candidate["expectancy_r"], baseline_expectancy=sec["expectancy_r"],
                        drawdown=candidate["drawdown_r"], baseline_drawdown=sec["drawdown_r"],
                        precision=candidate["precision"], baseline_precision=sec["precision"],
                        recall=candidate["recall"], baseline_recall=sec["recall"])
        if not can_promote(evidence):
            reasons.append(symbol + ":performance_or_risk")
    return dict(eligible=not reasons, mode=default_mode, reasons=reasons)
