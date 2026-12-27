"""Replays Power Query 11 (chain alias + Reliance counter move) over the repo's offtake
CSVs and ties the result to dashboard/data.js. Also guards the DAX rules:
 - MT/RBC offtake use the Is Brand Counter flag; Primary measures never do.
 - baseline-facing measures (FY26 actual, Has Actual, Actual NSV, Secondary Offtake) are MT-only.
"""
import csv, glob, json, re, unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
PQ = REPO / "PowerBI/PowerQuery"
DAX = REPO / "PowerBI/DAX"
CSVS = sorted(glob.glob(str(REPO / "PowerBI/RawDataFolders/Offtake_Monthly/offtake_store_article_*.csv")))


def _dash():
    t = (REPO / "dashboard/data.js").read_text()
    return json.loads(t[re.search(r"window\.DASH\s*=\s*", t).end():].rstrip().rstrip(";"))


def _replay():
    alias = {r["Alias"]: r["Chain"] for r in csv.DictReader(open(REPO / "PowerBI/SeedData/Masters/ChainAlias.csv", encoding="utf-8"))}
    master = {r["Chain"]: r["Channel"] for r in csv.DictReader(open(REPO / "PowerBI/SeedData/Masters/ChainMaster.csv", encoding="utf-8-sig"))}
    tot = {"MT": 0.0, "RBC": 0.0, "NO MATCH": 0.0}
    by_chain, unmapped, counter = {}, {}, 0.0
    for f in CSVS:
        for r in csv.DictReader(open(f, encoding="utf-8-sig", newline="")):
            try:
                v = float(r["NSV"] or 0)
            except ValueError:
                continue
            ch = r["Chain Name"].strip()
            k = ch.lower()
            ch = alias.get(k, ch)
            flag = "reliance" in ch.lower() and r["Store Type"].strip().lower() == "brand counter"
            if flag:
                ch = "Reliance Brand Counter"
                counter += v
            chan = master.get(ch)
            if chan is None:
                tot["NO MATCH"] += v
                unmapped[k] = unmapped.get(k, 0) + v
            elif flag or chan == "RBC":
                tot["RBC"] += v
            else:
                tot["MT"] += v
                by_chain[ch] = by_chain.get(ch, 0) + v
    return tot, by_chain, unmapped, counter


class Replay(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tot, cls.by_chain, cls.unmapped, cls.counter = _replay()
        cls.dash = _dash()

    def test_files_found(self):
        self.assertGreaterEqual(len(CSVS), 5)

    def test_mt_total_ties_to_data_js(self):
        self.assertAlmostEqual(self.tot["MT"], self.dash["offtake"]["total_fy27"], delta=0.5)

    def test_counter_isolated(self):
        self.assertAlmostEqual(self.counter, 2582.2, delta=1.0)
        self.assertAlmostEqual(self.tot["RBC"], self.counter, delta=0.5)

    def test_only_centro_unmapped(self):
        self.assertEqual(set(self.unmapped), {"centro"})
        self.assertLess(self.tot["NO MATCH"], 0.5)

    def test_reliance_mt(self):
        self.assertAlmostEqual(self.by_chain["Reliance Retail"], 4799.91, delta=0.5)


class DaxRules(unittest.TestCase):
    def test_mt_and_rbc_use_flag(self):
        s = (DAX / "01_CoreMeasures.dax").read_text()
        mt = re.search(r"Total MT NSV =(.*?)\n\n", s, re.S).group(1)
        rbc = re.search(r"Total RBC NSV =(.*?)\n\n", s, re.S).group(1)
        self.assertIn("[Is Brand Counter] = FALSE", mt)
        self.assertIn("[Is Brand Counter] = TRUE", rbc)

    def test_primary_never_uses_counter_flag(self):
        for p in list(PQ.glob("1[056]_*.pq")) + [DAX / "01_CoreMeasures.dax"]:
            for line in p.read_text().splitlines():
                if re.match(r"\s*Total Primary (NSV|Qty)\s*=", line) or "Fact_Primary" in p.name:
                    self.assertNotIn("Brand Counter", line, p.name)

    def test_baseline_measures_are_mt_only(self):
        f = (DAX / "03_Forecast_Measures.dax").read_text()
        for name in ("FY26 Actual Offtake", "Has Actual", "Actual NSV"):
            line = next(l for l in f.splitlines() if l.startswith(name + " ="))
            self.assertIn("[Total MT NSV]", line)
            self.assertNotIn("[Total Offtake NSV]", line)
        p = (DAX / "07_PrimaryAllocation_Measures.dax").read_text()
        self.assertIn("Secondary Offtake NSV = [Total MT NSV]", p)

    def test_offtake_nsv_converted_lakh_to_rupees(self):
        """Source NSV is lakh (NSV*1e5 ~ 0.54 x MRP Sales); model is rupees like Primary."""
        pq = (PQ / "11_Fact_OfftakeSales.pq").read_text()
        self.assertRegex(pq, r'ScaleNSV\s*=.*"Offtake NSV".*\*\s*100000')
        self.assertIn("FixChain = Table.TransformColumns(ScaleNSV", pq)
        # sanity on real data: lakh x 1e5 must sit below MRP sales value (rupees)
        n = mrp = 0.0
        for f in CSVS[:1]:
            for r in csv.DictReader(open(f, encoding="utf-8-sig", newline="")):
                try:
                    n += float(r["NSV"] or 0) * 100000
                    mrp += float(r["MRP Sales Value"] or 0)
                except ValueError:
                    pass
        self.assertTrue(0.3 < n / mrp < 0.8, n / mrp)

    def test_alias_csv_not_stale(self):
        import subprocess, sys
        r = subprocess.run([sys.executable, str(REPO / "scripts/build_chain_alias_csv.py"), "--check"])
        self.assertEqual(r.returncode, 0)


if __name__ == "__main__":
    unittest.main()
