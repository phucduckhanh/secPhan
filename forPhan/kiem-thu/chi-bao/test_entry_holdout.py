# © 2026 @phucduckhanh · forPhan · Bảo lưu mọi quyền.
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
import evaluate_entry_holdout as lab


class EntryHoldoutTests(unittest.TestCase):
    def test_context_uses_last_closed_4h_not_future(self):
        width = 240*60000
        context = {width: True, 2*width: False}
        self.assertFalse(lab.context_at(context, width-1))
        self.assertTrue(lab.context_at(context, width))
        self.assertTrue(lab.context_at(context, 2*width-1))
        self.assertFalse(lab.context_at(context, 2*width))

    def test_context_is_causal(self):
        bars = [(i*60000, 100+i/240, 102+i/240, 99+i/240, 101+i/240)
                for i in range(60*240)]
        cutoff = 55*240
        prefix = lab.context_4h(bars[:cutoff])
        full = lab.context_4h(bars)
        self.assertTrue(prefix)
        self.assertEqual(prefix, {t: v for t, v in full.items() if t <= cutoff*60000})


if __name__ == "__main__":
    unittest.main()
