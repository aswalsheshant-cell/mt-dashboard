"""Offtake by_brand must carry every FY that offtake carries (FY27 used to be 0).
 - data.js: brand split sums to the FY total; FY26 brand values are the frozen ones.
 - patch_offtake_new_months: fills by_brand, idempotent, never writes a partial FY."""
import copy, json, re, sys, unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "scripts"))
import build_dashboard_data as bd  # noqa: E402


def _offtake():
    t = (REPO / "dashboard/data.js").read_text()
    return json.loads(t[re.search(r"window\.DASH\s*=\s*", t).end():].rstrip().rstrip(";"))["offtake"]


class DataJs(unittest.TestCase):
    def test_brand_split_ties_to_total_each_fy(self):
        o = _offtake()
        for tag in o["fy_tags"]:
            if tag == "fy26":
                continue  # FY26 brand split comes from the frozen pivot (checked below)
            self.assertAlmostEqual(sum(b.get(tag) or 0 for b in o["by_brand"]), o["total_" + tag], delta=0.1, msg=tag)

    def test_fy26_brand_unchanged(self):
        o = _offtake()
        got = {b["name"]: b.get("fy26") for b in o["by_brand"] if b.get("fy26")}
        self.assertEqual(got["Mamaearth"], 26415.18)
        self.assertEqual(got["The Derma Co"], 3992.56)
        self.assertAlmostEqual(sum(got.values()), o["total_fy26"], delta=1.0)


class Patch(unittest.TestCase):
    def base(self):
        return {"by_chain": [], "by_zone": [], "by_state": [],
                "by_brand": [{"name": "A", "fy26": 10.0}], "fy_tags": ["fy26"], "total_fy26": 10.0,
                "months": [], "monthly": [], "months_fy26": [], "monthly_fy26": []}

    CM = {"X": {"Apr-26": 3.0, "May-26": 2.0}}
    ZSM = {("North", "Delhi"): {"Apr-26": 3.0, "May-26": 2.0}}
    BM = {"A": {"Apr-26": 1.0, "May-26": 1.5}, "B": {"Apr-26": 2.0, "May-26": 0.5}}

    def test_fills_brand_and_is_idempotent(self):
        o1 = bd.patch_offtake_new_months(self.base(), self.CM, self.ZSM, self.BM)
        o2 = bd.patch_offtake_new_months(copy.deepcopy(o1), self.CM, self.ZSM, self.BM)
        by = {b["name"]: b for b in o1["by_brand"]}
        self.assertEqual(by["A"]["fy27"], 2.5)
        self.assertEqual(by["B"]["fy27"], 2.5)
        self.assertEqual(by["A"]["fy26"], 10.0)
        self.assertEqual(o1["by_brand"], o2["by_brand"])
        self.assertAlmostEqual(sum(b["fy27"] for b in o1["by_brand"]), o1["total_fy27"], places=2)

    def test_partial_source_does_not_write_partial_brand(self):
        o = self.base()
        o["months_fy27"] = ["Apr-26", "May-26", "Jun-26"]
        o["monthly_fy27"] = [3.0, 2.0, 4.0]
        o["total_fy27"] = 9.0
        out = bd.patch_offtake_new_months(o, self.CM, self.ZSM, self.BM)
        self.assertTrue(all("fy27" not in b for b in out["by_brand"]))

    def test_no_brand_month_leaves_by_brand_alone(self):
        o = bd.patch_offtake_new_months(self.base(), self.CM, self.ZSM)
        self.assertEqual(o["by_brand"], [{"name": "A", "fy26": 10.0}])


if __name__ == "__main__":
    unittest.main()
