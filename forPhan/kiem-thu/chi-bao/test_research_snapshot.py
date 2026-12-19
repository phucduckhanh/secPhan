# © 2026 @phucduckhanh · Bảo lưu mọi quyền.
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "forPhan/scripts"))
from research_snapshot_wf import to_45m


class SnapshotTests(unittest.TestCase):
    def test_only_complete_utc_buckets(self):
        step = 900000
        rows = [(i*step, 10+i, 12+i, 9+i, 11+i, 1) for i in range(7)]
        result = to_45m(rows[1:])
        self.assertEqual(result, [(3*step, 13, 17, 12, 16, 3)])
        self.assertEqual(to_45m([rows[0], rows[2]]), [])

    def test_never_uses_next_bucket(self):
        rows = [(i*900000, 10, 11, 9, 10, 1) for i in range(4)]
        self.assertEqual(to_45m(rows)[0][-1], 3)
        self.assertEqual(len(to_45m(rows)), 1)
