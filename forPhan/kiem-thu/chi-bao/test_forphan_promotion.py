import sys
import unittest
from copy import deepcopy
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "nghien-cuu"))
from forphan_promotion import FLAGS, promotion_status


def fixture():
    def metrics(e, dd):
        return dict(trades=10, expectancy_r=e, pf=1.5, drawdown_r=dd,
                    precision=.6, recall=.5)
    folds = [dict(oos=[i*10, (i+1)*10], secPhan=metrics(.1, 1),
                  forPhan=metrics(.2, 1)) for i in range(3)]
    sec, candidate = metrics(.1, 2), metrics(.2, 2)
    sec["trades"] = candidate["trades"] = 30
    row = dict(secPhan=sec, forPhan=candidate, folds=folds, untouched_oos=True)
    return dict(source="PINE", proxy=False, selected_mode="Cân bằng",
                results={"BTCUSDT": {"Cân bằng": row}}, **dict.fromkeys(FLAGS, True))


class PromotionTests(unittest.TestCase):
    def status(self, proof):
        return promotion_status(proof, ["BTCUSDT"], "Cân bằng")

    def test_paired_reviewed_oos_can_pass(self):
        self.assertTrue(self.status(fixture())["eligible"])

    def test_rejects_proxy_missing_context_and_wrong_default(self):
        for change in ({"proxy": True}, {"reviewed": False}, {"selected_mode": "Bảo toàn"}):
            p = fixture()
            p.update(change)
            self.assertFalse(self.status(p)["eligible"])
        self.assertFalse(promotion_status(fixture(), ["BTCUSDT", "ETHUSDT"], "Cân bằng")["eligible"])

    def test_rejects_overlap_inconsistent_returns_and_risk(self):
        p = fixture()
        row = p["results"]["BTCUSDT"]["Cân bằng"]
        row["folds"][1]["oos"][0] = 9
        self.assertFalse(self.status(p)["eligible"])
        p = fixture()
        p["results"]["BTCUSDT"]["Cân bằng"]["forPhan"]["expectancy_r"] = .9
        self.assertFalse(self.status(p)["eligible"])
        p = fixture()
        p["results"]["BTCUSDT"]["Cân bằng"]["forPhan"]["drawdown_r"] = 3
        self.assertFalse(self.status(p)["eligible"])

    def test_rejects_nonfinite_and_equal_performance(self):
        p = fixture()
        row = p["results"]["BTCUSDT"]["Cân bằng"]
        row["forPhan"]["pf"] = float("nan")
        self.assertFalse(self.status(p)["eligible"])
        p = fixture()
        row = p["results"]["BTCUSDT"]["Cân bằng"]
        row["forPhan"] = deepcopy(row["secPhan"])
        for fold in row["folds"]:
            fold["forPhan"] = deepcopy(fold["secPhan"])
        self.assertFalse(self.status(p)["eligible"])


if __name__ == "__main__":
    unittest.main()
