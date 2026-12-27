"""Offtake NSV measures outside 01/03/07 were audited one by one. This pins each decision:
 05 Offtake per TDP -> MT basis | 07/09 article evidence -> raw on purpose |
 10 channel split -> counter = RBC bucket, Nykaa key bridged, nothing real left Unmapped |
 11/12 value labels -> rupees shown as L only after /100000."""
import csv, glob, re, unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
DAX = REPO / "PowerBI/DAX"
M = REPO / "PowerBI/SeedData/Masters"


def line(path, start):
    return next(l for l in (DAX / path).read_text().splitlines() if l.startswith(start))


class Decisions(unittest.TestCase):
    def test_offtake_per_tdp_is_mt(self):
        l = line("05_TDP_Measures.dax", "Offtake per TDP")
        self.assertIn("[Total MT NSV]", l)
        self.assertNotIn("[Total Offtake NSV]", l)

    def test_article_evidence_stays_raw_and_says_why(self):
        s7 = (DAX / "07_PrimaryAllocation_Measures.dax").read_text()
        s9 = (DAX / "09_ArticleAllocation_Eligibility.dax").read_text()
        self.assertIn("Deliberately the raw [Total Offtake NSV]", s7)
        self.assertIn("raw [Total Offtake NSV] on purpose", s9)

    def test_value_labels_divide_rupees_to_lakh(self):
        for f in ("11_ExportDisplay_Measures.dax", "12_TOT_Measures.dax"):
            s = (DAX / f).read_text()
            self.assertNotRegex(s, r'FORMAT \( v, "#,0\.0" \) & " L"', f)
            self.assertIn('FORMAT ( DIVIDE ( v, 100000 )', s)


class ChannelColumn(unittest.TestCase):
    def setUp(self):
        self.s = (DAX / "10_SIS_Reconciliation.dax").read_text()

    def test_counter_is_own_bucket_before_lookup(self):
        self.assertRegex(self.s, r'IF \( \'Fact Offtake Sales\'\[Is Brand Counter\], "RBC"')
        self.assertIn("Offtake RBC =", self.s)

    def test_nykaa_key_bridged_to_channel_map(self):
        self.assertIn('"Nykaa SS(fsn)"', self.s)

    def test_replay_no_real_chain_unmapped(self):
        cmap = {r["Chain"]: r["Channel"] for r in csv.DictReader(open(M / "ChannelMap_Chain.csv", encoding="utf-8-sig"))}
        alias = {r["Alias"]: r["Chain"] for r in csv.DictReader(open(M / "ChainAlias.csv", encoding="utf-8"))}
        left = {}
        for f in glob.glob(str(REPO / "PowerBI/RawDataFolders/Offtake_Monthly/offtake_store_article_*.csv")):
            for r in csv.DictReader(open(f, encoding="utf-8-sig", newline="")):
                ch = r["Chain Name"].strip()
                ch = alias.get(ch.lower(), ch)
                counter = "reliance" in ch.lower() and r["Store Type"].strip().lower() == "brand counter"
                if counter:
                    continue                      # -> "RBC"
                key = "Nykaa SS(fsn)" if ch == "Nykaa SS" else ch
                if key not in cmap:
                    left[ch] = left.get(ch, 0) + 1
        # the only chain left without a channel is the unmapped stray 'centro' (Rs 0.18 L)
        self.assertEqual(set(left), {"Centro"}, left)
        self.assertNotIn("Nykaa SS", left)
        self.assertNotIn("Reliance Retail", left)


if __name__ == "__main__":
    unittest.main()
