"""FY27 Primary-vs-Offtake gap must compare the same chains on both sides:
Primary = MT channel (eB2B/SIS out; Nykaa FSN bills eB2B), Offtake = MT chains minus Nykaa (FSN).
FY26 gap stays on its frozen basis (1,780.50 L)."""
import json, re, sys, unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "scripts"))
import build_dashboard_data as bd  # noqa: E402


def _dash():
    t = (REPO / "dashboard/data.js").read_text()
    return json.loads(t[re.search(r"window\.DASH\s*=\s*", t).end():].rstrip().rstrip(";"))


class DataJs(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.d = _dash()
        cls.g = cls.d["primary_offtake_gap"]

    def test_fy27_primary_is_mt_channel(self):
        rows = self.g["fy27"]["by_month"]["rows"]
        mt = next(c["nsv"] for c in self.d["detail_meta"]["fyx_primary"]["FY27"]["by_channel"] if c["name"] == "MT")
        self.assertAlmostEqual(sum(r["primary"] for r in rows), mt, delta=0.1)

    def test_fy27_offtake_excludes_fsn(self):
        o = self.d["offtake"]
        fsn = sum(o["gap_excluded_monthly_fy27"]["Nykaa (FSN)"])
        rows = self.g["fy27"]["by_month"]["rows"]
        self.assertAlmostEqual(sum(r["offtake"] for r in rows), o["total_fy27"] - fsn, delta=0.1)

    def test_fy27_gap_total_and_label(self):
        rows = self.g["fy27"]["by_month"]["rows"]
        self.assertAlmostEqual(sum(r["gap"] for r in rows), 3065.78, delta=0.1)
        self.assertTrue(self.g["fy27"]["by_month"]["comparable_note"].startswith("COMPARABLE"))
        self.assertEqual(self.g["fy27"]["scope"]["excluded_chains"], ["Nykaa (FSN)"])

    def test_no_fsn_chain_row(self):
        ch = self.g["fy27"]["by_chain"]
        names = {c["name"] for k in ("matched", "primary_only", "offtake_only") for c in ch[k]}
        self.assertNotIn("Nykaa (FSN)", names)

    def test_fy26_gap_unchanged(self):
        self.assertAlmostEqual(sum(r["gap"] for r in self.g["fy26"]["by_month"]["rows"]), 1780.50, delta=0.01)


class Block(unittest.TestCase):
    def inputs(self, with_mt=True):
        fyx = {"FY27": {"months_canon": ["Apr-26"], "monthly_canon": [110.0],
                        "by_chain": [{"name": "A", "nsv": 60.0}, {"name": "Nykaa (FSN)", "nsv": 10.0}]}}
        if with_mt:
            fyx["FY27"].update({"monthly_mt_canon": [100.0], "by_chain_mt": [{"name": "A", "nsv": 60.0}]})
        off = {"months_fy27": ["Apr-26"], "monthly_fy27": [90.0],
               "by_chain": [{"name": "A", "fy27": 50.0}, {"name": "Nykaa (FSN)", "fy27": 15.0}],
               "gap_excluded_monthly_fy27": {"Nykaa (FSN)": [15.0]}}
        return {"monthly_fy26": None}, off, fyx

    def test_like_for_like(self):
        w = bd.primary_offtake_gap_block(*self.inputs())["fy27"]
        r = w["by_month"]["rows"][0]
        self.assertEqual((r["primary"], r["offtake"], r["gap"]), (100.0, 75.0, 25.0))
        self.assertTrue(w["by_month"]["comparable_note"].startswith("COMPARABLE"))

    def test_falls_back_without_mt_series(self):
        w = bd.primary_offtake_gap_block(*self.inputs(with_mt=False))["fy27"]
        self.assertTrue(w["by_month"]["comparable_note"].startswith("NOT_FULLY_COMPARABLE"))
        self.assertEqual(w["by_month"]["rows"][0]["primary"], 110.0)


if __name__ == "__main__":
    unittest.main()
