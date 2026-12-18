# © 2026 @phucduckhanh · Bảo lưu mọi quyền.
from pathlib import Path
import json
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
import audit_binance_st_proxy as proxy


class BinanceSTProxyTests(unittest.TestCase):
    def test_proxy_is_causal_on_prefix(self):
        raw = [[i*60000, str(100+i), str(102+i), str(99+i), str(101+i), "1"]
               for i in range(300)]
        self.assertEqual(proxy.proxy_rows(raw[:250]), proxy.proxy_rows(raw)[:250])

    def test_mismatched_prices_reset_parity_warmup(self):
        rows = [dict(time=i, code=1 if i == 408 else 0) for i in range(410)]
        native = [dict(time=i, code=1 if i == 408 else 0) for i in range(410)]
        result = proxy.parity(rows, native, [dict(open_time=205)])
        self.assertEqual(result["common_bars"], 9)
        self.assertEqual(result["exact_matches"], 1)

    def test_published_report_bound_to_source(self):
        path = proxy.wf.SHARED / "doi-chieu/forphan-binance-st-proxy-20261218.json"
        report = json.loads(path.read_text())
        self.assertEqual(report["script_sha256"], proxy.wf.sha(Path(proxy.__file__)))
        self.assertEqual(len(report["results"]), 21)
        self.assertFalse(report["release_eligible"])


if __name__ == "__main__":
    unittest.main()
