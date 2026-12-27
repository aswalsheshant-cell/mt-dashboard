"""The measure dictionary must stay in step with the DAX files and model.bim.

It is generated (scripts/measure_dictionary.py). These tests fail if someone edits
a measure or its comment and forgets to regenerate, or if an owner is guessed.
"""
import csv
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import measure_dictionary as md  # noqa: E402


def _model_measures():
    model = json.loads((ROOT / "PowerBI" / "model.bim").read_text(encoding="utf-8"))["model"]
    table = next(t for t in model["tables"] if t["name"] == "_Measures")
    return table["measures"]


def test_one_row_per_model_measure():
    rows = md.build_rows()
    names = [r["Measure"] for r in rows]
    assert len(names) == len(set(names)), "duplicate measure names in the dictionary"
    assert set(names) == {m["name"] for m in _model_measures()}


def test_committed_files_are_current():
    out = subprocess.run([sys.executable, str(ROOT / "scripts" / "measure_dictionary.py"), "--check"],
                         capture_output=True, text=True)
    assert out.returncode == 0, out.stderr or out.stdout


def test_model_descriptions_come_from_the_dictionary():
    expected = md.describe(md._load_measures())
    for m in _model_measures():
        assert m["description"] == expected[m["name"]], m["name"]
        assert "Source: " in m["description"]
        assert "----" not in m["description"], f"section title leaked into {m['name']}"
        assert len(m["description"]) < 400, m["name"]


def test_owner_is_never_guessed():
    with (ROOT / "PowerBI" / "docs" / "MeasureDictionary.csv").open(encoding="utf-8", newline="") as fh:
        owners = {r["Owner"] for r in csv.DictReader(fh)}
    assert owners == {md.OWNER_PLACEHOLDER}


def test_documented_means_a_real_sentence():
    for r in md.build_rows():
        if r["Definition Status"] == "DOCUMENTED":
            assert len(r["Definition"]) >= 20, r["Measure"]
        else:
            assert r["Definition"].startswith("Not documented"), r["Measure"]


def test_every_page_measure_is_in_the_dictionary():
    pages = json.loads(md.PAGES_JSON.read_text(encoding="utf-8"))["pages"]
    in_dict = {r["Measure"] for r in md.build_rows()}
    for pg in pages:
        missing = [m for m in pg["measures"] if m not in in_dict and m not in pg.get("layout_names_not_in_model", [])]
        assert not missing, f"page {pg['page_id']} uses measures missing from the model: {missing}"
