# © 2026 @phucduckhanh · Bảo lưu mọi quyền.
from historical_pine_fixture import setUpModule, tearDownModule
from datetime import datetime, timedelta, timezone
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "forPhan/scripts"))
import native_review_batch as batch
from tv_audit_capture import sha


def score(expectancy):
    return dict(trade=dict(trades=30, expectancy_r=expectancy, pf=1.5, drawdown_r=2,
                           mfe_r=2, mae_r=.5, invalid_entries=0, orphan_exits=0, open_at_end=False),
                signals=dict(precision=.6, recall=.6, mean_latency_bars=1))


def synthetic_report(plan, plan_path):
    """Synthetic approval fixture only, never committed as evidence."""
    cutoff, digest = plan["cutoff_ms"], "a"*64
    folds = [dict(start=cutoff+1+i*100, end=cutoff+99+i*100,
                  sec=score(.1), **{"for": score(.2)}) for i in range(3)]
    mode_folds = [dict(train=[0, 210+i*40], validation=[210+i*40, 230+i*40],
                       oos=[230+i*40, 270+i*40], selected="balanced", fallback=False,
                       oos_selected=dict(precision=.6, recall=.6),
                       oos_balanced=dict(precision=.6, recall=.6)) for i in range(3)]
    rows = []
    mode_digests = {m: batch.modes.generate(m)[1] for m in batch.MODES}
    for market in plan["markets"]:
        identity = {k: market[k] for k in ("symbol", "timeframe")}
        paired = dict(identity, eligible_for_review=True, blocked_by=[], first_time=cutoff+1,
                      last_time=cutoff+1000, capture_sha256=[dict(sec=digest, **{"for": digest})],
                      sec=score(.1), **{"for": score(.2)}, folds=folds)
        advisory = dict(identity, cutoff_ms=cutoff, source_sha256=plan["pine_sha256"]["for"],
                        first_time=cutoff+1, last_time=cutoff+1000, bars=500, folds=mode_folds,
                        receipts={m: dict(capture_sha256=digest, probe_prefix_sha256=mode_digests[m])
                                  for m in batch.MODES})
        rows.append(dict(identity, eligible_for_manual_review=True, blocked_by=[], paired=paired, modes=advisory))
    return dict(scope="post_cutoff_native_batch_manual_review_only", cutoff_ms=cutoff,
                pine_sha256=plan["pine_sha256"], scripts_sha256=batch.script_hashes(),
                expected=len(rows), submitted=len(rows), eligible_for_manual_review=len(rows),
                ready_for_manual_review=True, release_eligible=False, results=rows,
                plan_sha256=sha(plan_path), manifest_sha256=digest)


class BatchReviewTests(unittest.TestCase):
    def test_invalid_entry_risk_cannot_pass_review(self):
        value = score(.2)
        self.assertTrue(batch.score_valid(value))
        value["trade"]["invalid_entries"] = 1
        self.assertFalse(batch.score_valid(value))

    def test_empty_and_duplicate_submissions(self):
        plan = json.loads(batch.PLAN.read_text())
        result = batch.build(plan, [])
        self.assertEqual(len(result["results"]), 96)
        self.assertEqual(result["eligible_for_manual_review"], 0)
        self.assertFalse(result["ready_for_manual_review"])
        self.assertFalse(result["release_eligible"])
        m = plan["markets"][0]
        with self.assertRaises(ValueError):
            batch.build(plan, [m, m])

    def test_review_requires_bound_approval_and_valid_evidence(self):
        plan = json.loads(batch.PLAN.read_text())
        with tempfile.TemporaryDirectory() as d:
            report_path, approval_path = Path(d)/"report.json", Path(d)/"approval.json"
            self.assertFalse(batch.review_status(batch.PLAN, report_path, approval_path)["passed"])
            report = synthetic_report(plan, batch.PLAN)
            report_path.write_text(json.dumps(report))
            approval = dict(reviewed=True, reviewer="Synthetic test",
                            reviewed_at=(datetime.now(timezone.utc)-timedelta(seconds=1)).isoformat(),
                            plan_sha256=sha(batch.PLAN), report_sha256=sha(report_path))
            approval_path.write_text(json.dumps(approval))
            self.assertTrue(batch.review_status(batch.PLAN, report_path, approval_path)["passed"])
            report["results"][0]["paired"]["for"]["trade"]["expectancy_r"] = float("nan")
            report_path.write_text(json.dumps(report))
            self.assertFalse(batch.review_status(batch.PLAN, report_path, approval_path)["passed"])
            approval["report_sha256"] = sha(report_path)
            approval_path.write_text(json.dumps(approval))
            self.assertFalse(batch.review_status(batch.PLAN, report_path, approval_path)["passed"])

    def test_fallback_and_overlapping_mode_windows_block(self):
        fold = dict(train=[0, 210], validation=[210, 230], oos=[230, 250],
                    selected="balanced", fallback=False,
                    oos_selected=dict(precision=.5, recall=.5), oos_balanced=dict(precision=.5, recall=.5))
        advisory = dict(bars=500, folds=[dict(fold) for _ in range(3)])
        self.assertFalse(batch.mode_folds_valid(advisory))
        advisory["folds"][0]["fallback"] = True
        self.assertFalse(batch.mode_folds_valid(advisory))


if __name__ == "__main__":
    unittest.main()
