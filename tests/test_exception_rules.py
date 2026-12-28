"""The exception rules table, its thresholds and its DAX flags must agree.

Owners, actions and due days are never filled in by a tool: they come from the business.
"""
import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RULES = ROOT / "PowerBI" / "SeedData" / "Masters" / "Exception_Rules.csv"
RAG = ROOT / "PowerBI" / "SeedData" / "Masters" / "RAG_Thresholds.csv"
DAX = (ROOT / "PowerBI" / "DAX" / "27_Exception_Measures.dax").read_text(encoding="utf-8")
PLACEHOLDER = "TBD (human)"
VALID_STATUS = {"READY", "NO_MEASURE"}


def _rows(path):
    with path.open(encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def _model():
    return json.loads((ROOT / "PowerBI" / "model.bim").read_text(encoding="utf-8"))["model"]


def _measure_names():
    t = next(t for t in _model()["tables"] if t["name"] == "_Measures")
    return {m["name"] for m in t["measures"]}


def test_rule_ids_are_unique_and_status_is_known():
    rows = _rows(RULES)
    ids = [r["Rule ID"] for r in rows]
    assert len(ids) == len(set(ids))
    assert all(r["Status"] in VALID_STATUS for r in rows)


def test_every_threshold_named_by_a_rule_exists():
    metrics = {r["Metric"] for r in _rows(RAG)}
    for r in _rows(RULES):
        assert r["Metric Key"] in metrics, f"{r['Rule ID']}: {r['Metric Key']} is not in RAG_Thresholds.csv"


def test_ready_rule_has_a_flag_in_the_dax_switch():
    for r in _rows(RULES):
        in_switch = re.search(rf'"{r["Rule ID"]}"\s*,\s*\[Exception Flag', DAX) is not None
        if r["Status"] == "READY":
            assert in_switch, f"{r['Rule ID']} is READY but has no flag in Exception Rule Flag"
        else:
            assert not in_switch, f"{r['Rule ID']} is {r['Status']} but is wired into the DAX"


def test_flags_used_in_the_switch_exist_as_measures():
    names = _measure_names()
    for flag in re.findall(r'"EX\d+",\s*\[([^\]]+)\]', DAX):
        assert flag in names, flag


def test_owner_action_due_are_not_guessed():
    for r in _rows(RULES):
        # either all three are still TBD, or the business has filled in all three
        pending = (r["Owner"] == PLACEHOLDER, r["Action"] == PLACEHOLDER, r["Due Days"] == "")
        assert all(pending) or not any(pending), f"{r['Rule ID']}: fill owner, action and due days together"


def test_no_rule_without_a_measure_is_ready():
    names = _measure_names()
    for r in _rows(RULES):
        if r["Status"] == "READY":
            assert r["Measure"].strip(), r["Rule ID"]
        else:
            assert r["Status"] == "NO_MEASURE" and not r["Measure"].strip(), r["Rule ID"]
    assert "Exceptions Open" in names


def test_table_is_in_the_model_with_an_integer_due_column():
    t = next(t for t in _model()["tables"] if t["name"] == "Exception Rules")
    cols = {c["name"]: c["dataType"] for c in t["columns"]}
    assert cols["Due Days"] == "int64"
    assert set(cols) == set(_rows(RULES)[0].keys())
