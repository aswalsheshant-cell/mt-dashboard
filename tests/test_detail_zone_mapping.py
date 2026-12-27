"""Detail rows take their zone from the confirmed customer-code mapping (CG + Vidarbha -> Central)."""
import sys
import unittest
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from restate_fy26_mt import mapped_zone  # noqa: E402

MAPPING = ROOT / "PowerBI" / "SeedData" / "Mapping" / "CustomerCode_Zone_State_Mapping.csv"


def _frame(code, tag):
    return pd.DataFrame({"Cust-SAP Code": [code], "Zone": [tag]})


class DetailZoneMappingTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.m = pd.read_csv(MAPPING, dtype=str).drop_duplicates("Customer Code")

    def test_chhattisgarh_customer_is_central_even_when_file_tag_says_west(self):
        row = self.m[self.m["State"] == "Chhattisgarh"].iloc[0]
        self.assertEqual(row["Zone"], "Central")
        self.assertEqual(mapped_zone(_frame(row["Customer Code"], "West")).iloc[0], "Central")

    def test_every_mapped_chhattisgarh_customer_is_central(self):
        ch = self.m[self.m["State"] == "Chhattisgarh"]
        self.assertTrue(len(ch) > 0)
        got = mapped_zone(pd.DataFrame({"Cust-SAP Code": ch["Customer Code"], "Zone": "West"}))
        self.assertTrue((got == "Central").all())

    def test_unmapped_customer_keeps_the_file_tag(self):
        self.assertEqual(mapped_zone(_frame("9999999", "North")).iloc[0], "North")

    def test_missing_customer_code_keeps_the_file_tag(self):
        self.assertEqual(mapped_zone(_frame(None, "East")).iloc[0], "East")

    def test_south_labels_are_normalised(self):
        row = self.m[self.m["Zone"] == "South-1"].iloc[0]
        self.assertEqual(mapped_zone(_frame(row["Customer Code"], "West")).iloc[0], "South 1")


def _fixture_row(code, tag, state, ean, po_type="Direct"):
    return {
        "FY": "FY27", "Month": "Apr'26", "Channel": "MT", "Inv. Date": "2026-04-01",
        "Cust-SAP Code": code, "Ship To Name": "Test Chain", "EAN No.": ean,
        "net_content": "100.0", "brand": "Mamaearth", "PPT Category": "Face Cleanser",
        "category": "Face", "sub_category": "Face Cleanser", "range": "Vitamin C",
        "Description": "Test Article", "MRP": 100.0, "Inv Qty": 10,
        "Inv. Net value(LOC)": 50000.0, "Inv. Tax Amount(LOC)": 5000.0,
        "Total MRP sales": 100000.0, "Avg Tot": 0.5, "MTD-Sale type": "Sales",
        "PO Type": po_type, "Chain name for Dashboard": "Test Chain", "Zone": tag, "State": state,
    }


class DetailRecordsWiringTests(unittest.TestCase):
    """detail_records_real() itself must apply the mapping, not only the helper."""

    def test_builder_puts_mapped_customer_in_central_and_keeps_unmapped_tag(self):
        import tempfile
        import build_dashboard_data as bdd
        m = pd.read_csv(MAPPING, dtype=str).drop_duplicates("Customer Code")
        cg = m[m["State"] == "Chhattisgarh"].iloc[0]["Customer Code"]
        rows = [
            _fixture_row(cg, "West", "Cg", "1111111111111"),                 # mapped: file tag says West
            _fixture_row("9999999", "North", "Delhi", "2222222222222"),       # unmapped: keeps its tag
            _fixture_row("1", "West", "Maharashtra", "3333333333333", po_type="Dist."),  # keeps Dist. subset non-empty
        ]
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            src = tmp / "Primary_Article_Monthly"
            src.mkdir()
            pd.DataFrame(rows).to_csv(src / "primary_article_test.csv", index=False)
            result = bdd.detail_records_real(tmp, max_rows=1000, output_dir=tmp / "shadow_output")
        recs = result[0]
        zone_by_state = {r["State"]: r["Zone"] for r in recs}
        self.assertEqual(zone_by_state.get("Cg"), "Central")
        self.assertEqual(zone_by_state.get("Delhi"), "North")


if __name__ == "__main__":
    unittest.main()
