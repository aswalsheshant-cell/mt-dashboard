"""primary_offtake_gap_block builds one window per FY it is given (THE ONE FY RULE).

FY28 must get its own Primary-vs-Offtake window the moment its article-level
Primary and Offtake arrive, without touching the FY27 window and without ever
reading another FY's Offtake series.
"""
import copy
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "scripts"))
import build_dashboard_data as b  # noqa: E402

M27 = ["Apr-26", "May-26"]
M28 = ["Apr-27", "May-27"]


def _fyx(months, mt, non_mt, chains):
    return {"months_canon": months, "monthly_canon": [100.0] * len(months),
            "by_channel": [{"name": "MT", "nsv": mt}, {"name": "EB2B", "nsv": non_mt}],
            "by_chain": [{"name": c, "nsv": v} for c, v in chains.items()]}


def _offtake(with_fy28=True):
    o = {"months_fy27": M27, "monthly_fy27": [90.0, 95.0],
         "by_chain": [{"name": "A", "fy27": 500.0, "fy28": 10.0}, {"name": "B", "fy27": 300.0}],
         "chain_month_fy27": {"A": {"Apr-26": 250.0, "May-26": 250.0}, "B": {"Apr-26": 150.0, "May-26": 150.0}}}
    if with_fy28:
        o.update({"months_fy28": M28, "monthly_fy28": [80.0, 85.0],
                  "chain_month_fy28": {"A": {"Apr-27": 4.0, "May-27": 6.0}}})
    return o


def _gap(fyx_all, offtake=None):
    return b.primary_offtake_gap_block({}, offtake or _offtake(), fyx_all)


FY27 = _fyx(M27, 95.0, 5.0, {"A": 120.0, "B": 80.0})
FY28 = _fyx(M28, 95.0, 5.0, {"A": 20.0})


def test_one_window_per_fy():
    g = _gap({"FY27": FY27, "FY28": FY28})
    assert g["fy27"] and g["fy28"]
    assert [r["month"] for r in g["fy28"]["by_month"]["rows"]] == M28


def test_fy27_window_unchanged_when_fy28_is_added():
    before = _gap({"FY27": FY27})["fy27"]
    after = _gap({"FY27": FY27, "FY28": FY28})["fy27"]
    assert json.dumps(before, sort_keys=True) == json.dumps(after, sort_keys=True)


def test_no_window_is_invented_without_offtake():
    g = _gap({"FY27": FY27, "FY28": FY28}, offtake=_offtake(with_fy28=False))
    assert "fy28" not in g and g["fy27"]
    assert _gap({})["fy27"] is None          # the fy27 key stays, null when absent


def test_fy28_chains_use_fy28_offtake_not_fy27():
    """A has 500 L of FY27 Offtake and 10 L of FY28 Offtake: the FY28 window must show 10."""
    g = _gap({"FY27": FY27, "FY28": FY28})
    a = next(r for r in g["fy28"]["by_chain"]["matched"] if r["name"] == "A")
    assert a["offtake"] == 10.0, a
    # the whole-FY fallback (no chain x month) reads the same FY's value too
    o = _offtake()
    o.pop("chain_month_fy28")
    a = next(r for r in _gap({"FY28": FY28}, offtake=o)["fy28"]["by_chain"]["matched"] if r["name"] == "A")
    assert a["offtake"] == 10.0, a
    # and chain B has no FY28 Offtake at all -> never borrowed from FY27
    assert all(r["name"] != "B" for r in g["fy28"]["by_chain"]["matched"])


def test_caveat_share_comes_from_the_data_not_a_typed_number():
    note = _gap({"FY28": FY28})["fy28"]["by_month"]["comparable_note"]
    assert "FY28 Primary total still includes EB2B/SIS (~5.0% of FY28 Primary" in note, note
    bare = dict(FY28)
    bare.pop("by_channel")
    note = _gap({"FY28": bare})["fy28"]["by_month"]["comparable_note"]
    assert "FY28 Primary total still includes EB2B/SIS;" in note and "~" not in note, note


def test_refresh_keeps_an_article_level_window_when_fyx_is_absent():
    old28 = _gap({"FY27": FY27, "FY28": FY28})["fy28"]
    obj = {"primary": {}, "offtake": _offtake(), "detail_meta": {"fyx_primary": {}},
           "primary_offtake_gap": {"fy26": None, "fy27": None, "fy28": old28}}
    b.refresh_primary_offtake_gap(obj)
    assert obj["primary_offtake_gap"]["fy28"] == old28


def test_todays_data_js_gap_is_what_the_function_returns():
    """Backward compatibility: generalising the block did not change today's FY26/FY27 output."""
    s = (REPO / "dashboard" / "data.js").read_text(encoding="utf-8")
    d = json.loads(s[s.index("{"): s.rindex("}") + 1])
    fresh = b.primary_offtake_gap_block(d["primary"], d["offtake"], copy.deepcopy(d["detail_meta"]["fyx_primary"]))
    assert json.dumps(fresh) == json.dumps(d["primary_offtake_gap"])
