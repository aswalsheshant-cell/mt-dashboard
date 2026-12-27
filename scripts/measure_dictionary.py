"""Measure dictionary for the Power BI model.

One row per DAX measure, built from the DAX files themselves, so it cannot
drift from the model. Nothing here invents a business meaning:

  * Definition      = the comment written above the measure in the .dax file.
                      If there is none, the row says so and shows a plain
                      reading of the formula instead (status FORMULA_ONLY).
  * Owner           = always "TBD (human)". Owners come from the business.
  * Pages           = taken from PowerBI/full_report_pages.json.

Outputs
  PowerBI/docs/MeasureDictionary.csv   full table (one row per measure)
  PowerBI/docs/MeasureDictionary.md    summary, coverage and how to maintain it
  model.bim measure descriptions       via describe(), used by build_model_bim.py

Usage
  python scripts/measure_dictionary.py            # write the CSV and the summary
  python scripts/measure_dictionary.py --check    # fail if the committed files are out of date
"""

import argparse
import csv
import io
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DAX_DIR = ROOT / "PowerBI" / "DAX"
PAGES_JSON = ROOT / "PowerBI" / "full_report_pages.json"
OUT_CSV = ROOT / "PowerBI" / "docs" / "MeasureDictionary.csv"
OUT_MD = ROOT / "PowerBI" / "docs" / "MeasureDictionary.md"

OWNER_PLACEHOLDER = "TBD (human)"

# DAX file -> business area. Name of the file prefix decides it, nothing guessed.
AREA_BY_FILE = {
    "01_CoreMeasures.dax": "Core / Executive",
    "02_PnL_Measures.dax": "P&L",
    "03_Forecast_Measures.dax": "Forecast",
    "04_Nielsen_Measures.dax": "Nielsen market share",
    "05_TDP_Measures.dax": "TDP / distribution",
    "06_DataQuality_Measures.dax": "Data quality",
    "07_PrimaryAllocation_Measures.dax": "Primary allocation",
    "08_ForecastQC_Measures.dax": "Forecast QC",
    "09_ArticleAllocation_Eligibility.dax": "Primary allocation",
    "10_SIS_Reconciliation.dax": "SIS reconciliation",
    "11_ExportDisplay_Measures.dax": "Export / display",
    "12_TOT_Measures.dax": "TOT (trade margin)",
    "13_CM2_Measures.dax": "CM2",
    "14_SecondarySales_Measures.dax": "Distributor secondary",
    "15_Promo_Measures.dax": "Promotions",
    "16_PriceVolume_Measures.dax": "Price / volume",
    "17_Account_Share_Measures.dax": "Account share",
    "18_Nielsen_Brand_Cut_Measures.dax": "Nielsen market share",
    "19_Dynamic_Drill_Measures.dax": "Dynamic drill",
    "20_Store_Type_Pack_Measures.dax": "Store type / pack",
    "21_TDP_Focus_Measures.dax": "TDP / distribution",
    "22_FullReport_Measures.dax": "Full report",
    "23_FieldParameter_Measures.dax": "Field parameters",
    "24_Primary_Target_Scorecard_Measures.dax": "Primary target scorecard",
    "25_NPD_Measures.dax": "NPD tracker",
    "26_Q3_Target_Measures.dax": "Q3 target",
    "27_Exception_Measures.dax": "Exception rules",
}

CSV_COLUMNS = [
    "Measure", "Area", "Definition", "Definition Status", "Formula Reading",
    "Unit (from name)", "Hidden Helper", "Depends On Measures", "Tables Used",
    "Pages", "Owner", "Source File",
]


# ---------------------------------------------------------------- parsing

def _load_measures():
    sys.path.insert(0, str(ROOT / "scripts"))
    import build_model_bim as b  # same parser the model uses
    measures, _, _ = b.parse_dax_measures(DAX_DIR)
    return measures


def _comment_above(lines, name):
    """The // comment block directly above `name = ...` (divider lines dropped)."""
    idx = None
    for i, line in enumerate(lines):
        if line.startswith(name) and re.match(r"^\s*=(?!=)", line[len(name):]):
            idx = i
            break
        if line.startswith("[" + name + "]") and re.match(r"^\s*=(?!=)", line[len(name) + 2:]):
            idx = i
            break
    if idx is None:
        return ""
    out = []
    j = idx - 1
    while j >= 0 and lines[j].strip().startswith("//"):
        text = lines[j].strip().lstrip("/").strip()
        # "// ---------- SECTION ----------" or "// ===== X =====" is a section
        # title, not a meaning for the measure under it: stop there.
        if re.match(r"^[-=─_*]{3,}", text):
            break
        text = re.sub(r"\s*[-=─]{3,}\s*$", "", text)  # "... text ----------" -> "... text"
        if text:
            out.append(text)
        j -= 1
    out.reverse()
    return " ".join(out).strip()


def _unit_from_name(name):
    n = name.lower()
    if "%" in n or n.endswith(" pct"):
        return "percent"
    if "bps" in n:
        return "basis points"
    if "(cr)" in n or " cr" in n.split("(")[-1:]:
        return "crore"
    if "(lacs)" in n or "lakh" in n or "(lakh)" in n:
        return "lakh"
    if "qty" in n or "units" in n:
        return "quantity"
    if any(w in n for w in ("flag", "status", "label", "arrow", "colour", "color", "text", "title")):
        return "text / flag"
    return "number (not stated in name)"


def _strip_comments(expr):
    """Drop // comments (inline ones and the section titles the parser leaves at the end)."""
    return "\n".join(re.sub(r"\s//.*$|^//.*$", "", ln) for ln in expr.split("\n"))


def _formula_reading(expr, measure_names):
    """A plain restatement of the formula. Describes what it does, not what it means."""
    flat = re.sub(r"\s+", " ", _strip_comments(expr)).strip()
    m = re.match(r"^SUM \( '?([^'\[]+)'?\[([^\]]+)\] \)$", flat)
    if m:
        return f"Total of {m.group(1)}[{m.group(2)}] for the current filters."
    m = re.match(r"^DIVIDE \( (\[[^\]]+\]), (\[[^\]]+\])", flat)
    if m:
        return f"{m.group(1)} divided by {m.group(2)}; blank when the divisor is zero."
    m = re.match(r"^CALCULATE \( (\[[^\]]+\]),", flat)
    if m:
        return f"{m.group(1)} with the filters changed inside the formula."
    m = re.match(r"^CALCULATE \( (SUM|COUNT|COUNTROWS|DISTINCTCOUNT|AVERAGE|MAX|MIN)", flat)
    if m:
        return f"{m.group(1)} calculated under filters set inside the formula."
    if flat.startswith(("IF (", "SWITCH (")):
        return "Returns a label or flag based on conditions in the formula."
    if flat.startswith("SUMX ("):
        return "Row-by-row sum over the table named in the formula."
    m = re.match(r"^(COUNTROWS|DISTINCTCOUNT|COUNT|AVERAGE|MAX|MIN|SELECTEDVALUE) \( (.*)", flat)
    if m:
        word = {"COUNTROWS": "Row count of", "DISTINCTCOUNT": "Distinct count of", "COUNT": "Count of",
                "AVERAGE": "Average of", "MAX": "Highest value of", "MIN": "Lowest value of",
                "SELECTEDVALUE": "The single value picked in"}[m.group(1)]
        ref = re.search(r"'([^']+)'(?:\[([^\]]+)\])?", m.group(2))
        if ref:
            target = ref.group(1) + (f"[{ref.group(2)}]" if ref.group(2) else "")
            return f"{word} {target} for the current filters."
    if flat.startswith("DIVIDE ("):
        return "A ratio (DIVIDE): blank when the divisor is zero; read the DAX file for the two parts."
    if flat.startswith(("CALCULATE ( CONCATENATEX", "CONCATENATEX (")):
        return "A text list built from the rows in the current filters."
    if flat.startswith("VAR "):
        return "Multi-step formula (uses VAR); read the DAX file for the steps."
    refs = [r for r in dict.fromkeys(re.findall(r"(?<![\w'\]])\[([^\]]+)\]", flat)) if r in measure_names]
    if refs:
        shown = ", ".join(f"[{r}]" for r in refs[:4])
        more = f" (+{len(refs) - 4} more)" if len(refs) > 4 else ""
        return f"Calculated from {shown}{more}."
    return "Calculated directly from model columns; see the formula in the DAX file."


def _depends_on(expr, own_name, measure_names):
    expr = _strip_comments(expr)
    refs = re.findall(r"(?<![\w'\]])\[([^\]]+)\]", expr)
    return [r for r in dict.fromkeys(refs) if r in measure_names and r != own_name]


def _tables_used(expr, table_names):
    expr = _strip_comments(expr)
    found = re.findall(r"'([^']+)'\[", expr) + re.findall(r"(?<![\w'])([A-Za-z_][\w ]*?)\[", expr)
    return [t for t in dict.fromkeys(x.strip() for x in found) if t in table_names]


def _page_map():
    if not PAGES_JSON.exists():
        return {}
    data = json.loads(PAGES_JSON.read_text(encoding="utf-8"))
    out = defaultdict(list)
    for pg in data.get("pages", []):
        label = f"{pg.get('page_id')} {pg.get('name')}"
        for m in pg.get("measures", []):
            if label not in out[m]:
                out[m].append(label)
    return out


def _table_names():
    bim = ROOT / "PowerBI" / "model.bim"
    if not bim.exists():
        return set()
    model = json.loads(bim.read_text(encoding="utf-8"))["model"]
    return {t["name"] for t in model["tables"]}


# ---------------------------------------------------------------- build

def build_rows(measures=None):
    measures = measures if measures is not None else _load_measures()
    names = {m["name"] for m in measures}
    tables = _table_names()
    pages = _page_map()
    cache = {}
    rows = []
    for m in measures:
        src = m["source"]
        if src not in cache:
            cache[src] = (DAX_DIR / src).read_text(encoding="utf-8").split("\n")
        comment = _comment_above(cache[src], m["name"])
        if len(comment) < 20:  # "RBC Status", "TDP Growth": a label, not a meaning
            comment = ""
        reading = _formula_reading(m["expression"], names)
        rows.append({
            "Measure": m["name"],
            "Area": AREA_BY_FILE.get(src, "Other"),
            "Definition": comment or "Not documented in the DAX file. Owner to confirm the business meaning.",
            "Definition Status": "DOCUMENTED" if comment else "FORMULA_ONLY",
            "Formula Reading": reading,
            "Unit (from name)": _unit_from_name(m["name"]),
            "Hidden Helper": "yes" if m["name"].startswith("_") else "no",
            "Depends On Measures": "; ".join(_depends_on(m["expression"], m["name"], names)),
            "Tables Used": "; ".join(_tables_used(m["expression"], tables)),
            "Pages": "; ".join(pages.get(m["name"], [])),
            "Owner": OWNER_PLACEHOLDER,
            "Source File": src,
        })
    rows.sort(key=lambda r: (r["Area"], r["Measure"]))
    return rows


def describe(measures):
    """{measure name: description text} for model.bim. Short, tooltip friendly."""
    out = {}
    for r in build_rows(measures):
        if r["Definition Status"] == "DOCUMENTED":
            text = r["Definition"]
        else:
            text = r["Formula Reading"] + " (meaning not yet documented)"
        if len(text) > 220:
            text = text[:217].rstrip() + "..."
        pages = [p for p in r["Pages"].split("; ") if p]
        if pages:
            shown = "; ".join(p.split(" ", 1)[0] for p in pages[:6]) + (f" +{len(pages) - 6}" if len(pages) > 6 else "")
            text += f" Pages: {shown}."
        out[r["Measure"]] = f"{text} Source: {r['Source File']}"
    return out


# ---------------------------------------------------------------- output

def render_csv(rows):
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=CSV_COLUMNS, lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
    return buf.getvalue()


def render_md(rows):
    total = len(rows)
    doc = sum(1 for r in rows if r["Definition Status"] == "DOCUMENTED")
    on_pages = sum(1 for r in rows if r["Pages"])
    page_doc = sum(1 for r in rows if r["Pages"] and r["Definition Status"] == "DOCUMENTED")
    helpers = sum(1 for r in rows if r["Hidden Helper"] == "yes")
    by_area = defaultdict(lambda: [0, 0])
    for r in rows:
        by_area[r["Area"]][0] += 1
        by_area[r["Area"]][1] += r["Definition Status"] == "DOCUMENTED"
    lines = [
        "# Measure Dictionary",
        "",
        "Generated by `scripts/measure_dictionary.py` from the DAX files. Do not edit by hand.",
        "Full table: `PowerBI/docs/MeasureDictionary.csv` (one row per measure).",
        "Column meanings are in `DataDictionary.md`; this file covers measures.",
        "",
        "## Where it stands",
        "",
        f"- Measures in the model: **{total}** ({helpers} are hidden helpers that start with `_`).",
        f"- Meaning written in the DAX file: **{doc}** of {total}.",
        f"- Measures used on a report page: **{on_pages}**; of those, meaning written: **{page_doc}**.",
        f"- Owner: **{OWNER_PLACEHOLDER}** on every row. Owners come from the business, not from this tool.",
        "",
        "`FORMULA_ONLY` means nobody has written what the measure means. The CSV shows a plain",
        "reading of the formula for those, which says what it calculates, not what it means",
        "for the business. The owner should confirm those that sit on a page leadership sees.",
        "",
        "## By area",
        "",
        "| Area | Measures | Meaning written | Still to document |",
        "|---|---|---|---|",
    ]
    for area in sorted(by_area):
        n, d = by_area[area]
        lines.append(f"| {area} | {n} | {d} | {n - d} |")
    lines += [
        "",
        "## Page measures still without a written meaning",
        "",
        "These are on a report page but have no comment above them in the DAX file. Fix these first.",
        "",
        "| Measure | Area | Pages |",
        "|---|---|---|",
    ]
    todo = [r for r in rows if r["Pages"] and r["Definition Status"] == "FORMULA_ONLY"]
    for r in todo:
        pages = r["Pages"].split("; ")
        shown = "; ".join(pages[:2]) + (f" (+{len(pages) - 2})" if len(pages) > 2 else "")
        lines.append(f"| {r['Measure']} | {r['Area']} | {shown} |")
    lines += [
        "",
        "## How to add a meaning",
        "",
        "1. Open the measure's `.dax` file under `PowerBI/DAX/`.",
        "2. Write one or two `//` lines directly above the measure: what it counts, the unit,",
        "   and the period it covers. A blank line between the comment and the measure breaks the link.",
        "3. Run `python scripts/measure_dictionary.py` and `python scripts/build_model_bim.py --out PowerBI/model.bim`.",
        "4. Commit the DAX file, the CSV, this file and `model.bim` together.",
        "",
        "The text above a measure also becomes its tooltip in the Power BI field list.",
        "`tests/test_measure_dictionary.py` fails if the committed CSV, this file or the model",
        "descriptions fall out of step with the DAX files.",
        "",
    ]
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true", help="fail if committed outputs are stale")
    args = ap.parse_args()
    rows = build_rows()
    csv_text, md_text = render_csv(rows), render_md(rows)
    if args.check:
        stale = [p.name for p, t in ((OUT_CSV, csv_text), (OUT_MD, md_text))
                 if not p.exists() or p.read_text(encoding="utf-8") != t]
        if stale:
            sys.exit("Out of date: " + ", ".join(stale) + ". Run python scripts/measure_dictionary.py")
        print("Measure dictionary is up to date.")
        return
    OUT_CSV.write_text(csv_text, encoding="utf-8")
    OUT_MD.write_text(md_text, encoding="utf-8")
    c = Counter(r["Definition Status"] for r in rows)
    print(f"{len(rows)} measures | documented {c['DOCUMENTED']} | formula only {c['FORMULA_ONLY']}")


if __name__ == "__main__":
    main()
