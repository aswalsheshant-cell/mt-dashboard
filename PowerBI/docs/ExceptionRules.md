# Exception Rules

One list of the things that should reach a person, who owns each one, and what the
owner is expected to do. Built so leadership looks at exceptions first, not at every number.

**Status:** table and measures are built and tested in the repo. Not opened in Power BI
Desktop. Owners, actions and due days are not filled in; they come from the business.

## What is in the model

| Piece | File | What it does |
|---|---|---|
| `Exception Rules` table | `SeedData/Masters/Exception_Rules.csv` via `PowerQuery/67_Exception_Rules.pq` | The rule list: id, name, metric, measure, trigger, owner, action, due days, status, note |
| Thresholds | `Dim RAG Threshold` (already in the model) | The numbers that decide a breach. Not repeated in the rules table |
| Measures | `DAX/27_Exception_Measures.dax` | `Exceptions Open`, `Exceptions Not Judged`, `Exceptions Open Without Owner`, `Exceptions Summary`, `Exception Rule Flag` and one flag per rule |

## The rules today

| Rule | Trigger | Status |
|---|---|---|
| EX01 Achievement below amber | `Achievement %` is below the amber boundary | READY |
| EX02 MoM growth below amber | `MoM Growth %` is below the amber boundary | READY |
| EX03 Run rate behind | Required run rate divided by current run rate is above the amber bound (At Risk or Critical) | READY |
| EX04 Mapping completeness below amber | Threshold exists; no Power BI measure confirmed | NO_MEASURE |
| EX05 Sell-through below amber | Threshold exists; what it divides by what is not confirmed | NO_MEASURE |

Only READY rules are counted. EX04 and EX05 are listed so they are not forgotten, and show
up under `Exceptions Not Judged` until a measure is confirmed.

## How a flag reads

Each rule flag returns **1** (breached), **0** (fine) or **blank** (cannot be judged: no actuals,
no threshold row, or the rule is not READY). Missing data is never drawn as zero.
Read `Exceptions Open` next to `Exceptions Not Judged`, so a 0 cannot hide a rule that was never checked.

The flags follow the slicers. On a card they judge the whole selection. In a table with
chains on the rows they judge each chain, which gives you the list of chains that have an exception.

## Suggested visuals (build in Desktop)

1. Card: `Exceptions Summary`.
2. Table, rows from `Exception Rules` (Rule ID, Rule Name, Owner, Action, Due Days) plus `Exception Rule Flag`; filter the visual to flag = 1.
3. Table or matrix, Chain on rows, `Exceptions Open` as the value; sort high to low.

## What the owner has to supply

These are decisions for MT Analytics and the metric owners. None were guessed.

1. **Owner** for each rule (a person or role). Until named, the row shows `TBD (human)`.
2. **Action** each owner takes when the rule trips, and **Due Days**.
3. **EX03:** does At Risk count as an exception, or only Critical?
4. **EX04:** which Power BI measure is the mapping completeness number?
5. **EX05:** what does sell-through divide by what? No code reads this threshold today.
6. **Any other rule** you want (for example data-quality counts). Give the metric, the threshold and the owner.
7. Whether page 22 (Operational Alerts) should read from this table or from a separate alerts feed.
   Page 22 stays blocked until that is decided (`config/pending_inputs.yml`, item ALERT_RULES).

## How to add a rule

1. Add a row to `SeedData/Masters/Exception_Rules.csv`. If the metric needs a new threshold, add it in `config/analytics_config.json` ("rag") and regenerate (`scripts/build_rag_threshold_seed.py`).
2. Add a flag measure in `DAX/27_Exception_Measures.dax` and a line for the new id in `Exception Rule Flag`.
3. Run `python scripts/build_model_bim.py --out PowerBI/model.bim`, `python scripts/measure_dictionary.py` and `python scripts/build_quicksetup.py`.
4. `tests/test_exception_rules.py` fails if a READY rule has no matching flag, or a threshold or measure it names does not exist.
