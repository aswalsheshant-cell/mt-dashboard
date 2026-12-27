"""Build PowerBI/SeedData/Masters/ChainAlias.csv (Alias -> Chain Master name).

Source of truth for spellings = CHAIN_ALIASES in build_dashboard_data.py (the
same list the HTML pipeline uses). The HTML canonical names differ a little
from Chain Master names, so BRIDGE maps them across. Only aliases whose final
chain exists in ChainMaster.csv are written.

  python scripts/build_chain_alias_csv.py          # write the CSV
  python scripts/build_chain_alias_csv.py --check  # exit 1 if the CSV is stale
"""
import csv, io, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import build_dashboard_data as B  # noqa: E402

OUT = ROOT / "PowerBI/SeedData/Masters/ChainAlias.csv"
MASTER = ROOT / "PowerBI/SeedData/Masters/ChainMaster.csv"

# HTML canonical name -> Chain Master name
BRIDGE = {
    "DMart": "D-Mart", "Nykaa (FSN)": "Nykaa SS", "Metro C&C": "Metro CNC",
    "Sancus (RMT)": "RMT-Sancus", "Walmart": "Walmart CNC", "Spencer": "Spencers",
    "Sasta Sundar": "SastaSundar", "Frankross": "Frank Ross", "Trent/Westside": "Trent",
    "VMM": "Vishal Mega Mart",
}
# spellings seen in raw offtake files that CHAIN_ALIASES may not list
EXTRA = {"sancus(rmt)": "RMT-Sancus", "frankros": "Frank Ross", "spencer": "Spencers",
         "trends": "Trent", "ssl": "Shoppers Stop", "ratandeep": "Ratnadeep",
         "ratanadeep": "Ratnadeep", "beauty & nutrie": "B&N", "metro cnc": "Metro CNC",
         "wh-smith": "WH-Smith", "vmm": "Vishal Mega Mart", "fsn": "Nykaa SS"}


def build():
    with open(MASTER, newline="", encoding="utf-8-sig") as f:
        chains = {r["Chain"] for r in csv.DictReader(f)}
    rows = {}
    for canon, aliases in B.CHAIN_ALIASES:
        final = BRIDGE.get(canon, canon)
        if final not in chains:
            continue
        for a in [canon] + list(aliases):
            rows[a.strip().lower()] = final
    for a, c in EXTRA.items():
        if c in chains:
            rows[a] = c
    for c in chains:
        rows[c.lower()] = c
    rows.pop("", None)
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(["Alias", "Chain"])
    for a in sorted(rows):
        w.writerow([a, rows[a]])
    return buf.getvalue()


if __name__ == "__main__":
    text = build()
    if "--check" in sys.argv:
        ok = OUT.exists() and OUT.read_text(encoding="utf-8") == text
        print("ChainAlias.csv", "OK" if ok else "STALE")
        sys.exit(0 if ok else 1)
    OUT.write_text(text, encoding="utf-8")
    print("wrote", OUT, text.count("\n") - 1, "aliases")
