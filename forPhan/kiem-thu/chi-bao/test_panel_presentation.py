# © 2026 @phucduckhanh · Bảo lưu mọi quyền.
import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "forPhan/scripts"))
import native_holdout_gate as gate

PINE = (ROOT / "forPhan/tradingview/forPhan.pine").read_text()


class PanelPresentationTests(unittest.TestCase):
    def test_reference_is_drawn_after_queued_rows(self):
        loop = PINE.index("while ri < rR.size()")
        reference = PINE.index("f_frameCell(1, 10, refTf, dRef, tRef, true, 5)")
        self.assertGreater(reference, loop)
        self.assertGreater(PINE.index("panel.cell(2, 10, filterRef ?"), reference)
        self.assertEqual(PINE.count("f_frameCell(1, 10, refTf, dRef, tRef, true, 5)"), 1)

    def test_adx_is_context_only_and_uses_closed_chart_bar(self):
        self.assertIn("float srcAdx = barstate.isconfirmed ? adx : adx[1]", PINE)
        self.assertIn('ADX " + f_num(srcAdx)', PINE)
        self.assertNotIn("srcAdx", PINE[PINE.index("f_agree(int s)"):PINE.index("// 3. CHỈ BÁO")])

    def test_old_native_evidence_is_stale_for_current_source(self):
        plan = json.loads((ROOT / "forPhan/kiem-thu/native-holdout-plan-20261218.json").read_text())
        self.assertNotEqual(plan["fingerprints"]["pine"]["for"], gate.fingerprints()["pine"]["for"])
        with self.assertRaisesRegex(ValueError, "stale"):
            gate.make_plan(gate.REFERENCE, plan["cutoff_ms"])


if __name__ == "__main__":
    unittest.main()
