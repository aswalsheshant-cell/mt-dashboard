# Project State

Single source of truth for where this project is, so a resumed environment does
not have to reconstruct weeks of work from conversation history. The SessionStart
hook prints the "Next Approved Task" section on every resume.

**Contains no confidential data.** No employee name, employee ID, incentive
amount or DMS client identity belongs in this file — counts only.

Update after a **validated** milestone, then commit and push with that milestone.

---

## V1 Status — CONDITIONALLY READY

**Code is closed. One external business input is outstanding.** Real Windows
acceptance (2026-09-12) proved the dashboard reproduces completely from a fresh
clone — 44 states, 0 failures, 0 JS errors — and proved the incentive scripts
correctly resolve real paths (space + `&` included) and fail safely when an
input's shape doesn't match. It also found that the company's live FY27 slab
master is a different shape from what `--slabs` expects (see
`docs/RUNBOOK.md` §"The slab file must be the flattened Designation schema").

That gap is an **external business input, not a code defect**: no reproducibility
failure, no fabricated output, no invariant broken. `read_slabs()` now names the
exact expected schema and exits cleanly rather than crashing — verified against
a synthetic fixture shaped like the real matrix workbook.

**Blocking full closure:** locate or (once, by a person, against the incentive
communication) produce the flattened, `Designation`-keyed slab file. Everything
else in `docs/RUNBOOK.md` §5 is unaffected.

Source workbooks live at `D:\sALES & eXPENSES` (local Windows storage, outside
Git by design). The repository stores how to find them, never the files. See
`docs/RUNBOOK.md` section 0.

### V1.1 backlog — deliberately deferred, none of it blocking

- Rename the four `@agent-*` handles in CLAUDE.md to the skills that deliver them
- Decide the boundary between `executive-commercial-storytelling` and
  `mt-executive-storytelling` (both carry unique content; neither should be deleted)
- `require()` is duplicated across three incentive scripts — could import from
  `scripts/input_paths.py`
- CLAUDE.md redistribution (invariants stay; the routing table is procedural)
- Continuous-learning loop: recommendation -> expected impact -> action -> actual
  -> variance -> learning
- Move source workbooks to approved company storage if the D: drive becomes a
  backup or access concern — that changes one environment variable, no code

---

## Current Phase

Phase 4 complete — commercial analytics validated; incentive foundation gated on
business inputs. Environment resilience added. Knowledge base (KA-01..KA-10) and
the governed incentive Excel working model are built and validated; the workbook
produces no payout while mandatory decisions are open.

## Last Validated Commit

Main snapshot checked 2026-10-09: `6ebbf93` (PR #303 merge — B2 resolved).
B5 remains blocked pending retained evidence.

2026-10-09: #303 `6ebbf93` (B2: 109 owner-approved chain mappings applied);
2026-10-08: #302 `f3ef0c2` (B1/CB-01 Decision 3: FY26 restated to MT basis).
Earlier: #300 `bf64ffd` (Nielsen cuts, store cuts, TDP view, Power BI kit);
#292 `f5237cd`, #293 `b856912`, #278 `f327e22`, #277 `32f4ef6`,
#280 `6e0ae98`, #282 `fb62b0a`.
Previous certification: `154b370`, 2026-09-26 (see "Final certification —
2026-09-26" below; its "Open PRs" list is history, not current state).
Current open PRs, issues and blocker states are machine-readable in
`config/project_state.yml`; `tests/test_repo_state_consistency.py` fails when
this file or the blocker pack contradicts it.

> A milestone's own commit hash does not exist while this file is being written
> for it, so this section is corrected in the **next** commit. Check it against
> `git log --oneline -1` on resume; the hook prints both.

## Next Approved Task

**Blockers resolved: B1, B2.** Feature freeze lifted by owner on 2026-10-08.

- **B1 RESOLVED** (2026-10-09): PR #302 restated FY26 Primary on MT basis (Rs 30,684.99 L).
  `mt_channel_reconciliation.py` exits 0; CI step is blocking (no `continue-on-error`).
  All three CB-01 decisions applied (MT-only views, Nykaa under eB2B, FY26 restatement).
- **B2 RESOLVED** (2026-10-09): PR #303 applied 109 owner-approved chain mappings
  (Rs 7,271.61 L, 77% of register). 157 pending lines fall back to governed hierarchy.
  Issue #120 closed. PR #119 stays frozen evidence at `51487b6`.

**Open blockers — all waiting on business inputs:**

- **B3** — CM2 expense scope. MT Direct DN claims live (#229). Distributor claims
  (#267) on HOLD pending Finance (full Jul/Aug DN register, FY27 CM2 scope).
- **B4** — Power BI P&L assumptions. Finance must supply approved AssumptionTable
  rows for Jun/Jul/Aug'26 and confirm Apr/May'26.
- **B5** — `BLOCKED_PENDING_DESKTOP_EVIDENCE`. Needs one Power BI Desktop session
  on Windows: FY parser + CM2 Cases 2–9 + L3M/L6M rolling averages per
  `docs/evidence/B5_RUN_SHEET.md`.
- **B6** — Incentive V1 business decisions. Decisions (a)–(e) + target basis,
  C1–C6, caps, proration from MT Leadership, Finance, MT Ops, HR.

Open PRs held on blockers: none. The two that were on hold were closed as superseded on 2026-10-11, their method and builders now on main with branches kept as evidence. B3 distributor claims still wait on Finance. Open issues: none.

**Business input closure — the work is now waiting on people, not on data.**
`incentive_working/target_scope_decision_pack.md` is the pack to send. Open items,
each with an owner and a value, are in `08_Exceptions` and `12_Rule_Decisions`:
  (a) MT Leadership — are North and Central H1-only? (~Rs 5,091.77 L)
  (b) MT Leadership — 5 accounts with no target row (Nykaa, Sancus, Ratnadeep,
      Guardian, Vijetha, ~Rs 2,598.18 L); and are 445 D-Mart stores with no WoA
      deployment inside the incentive measurement scope? (Rs 7,535.62 L of actuals)
  (c) Finance — Rs 2,456.83 L of the target gap is explained by nothing
  (d) MT Ops — 28 WoA signatures (largest role line Rs 6,398.95 L) + 3 exceptions
  (e) HR — 9 unpayable grades (5 `#N/A`, 4 blank)
Still outstanding: target basis (Primary vs Offtake), C1-C6, caps, proration.
Do NOT calculate any incentive payout. Do NOT start NPD, OSA/OOS,
profitability or persona reporting — all gated.
Do NOT start the Power BI incentive dashboard.
One bounded component per run: implement, validate, commit, stop.

## Power BI full report: in progress (updated 2026-10-11, branch claude/gallant-shannon-wou27y)

Static work is done and pushed. Nothing here is Desktop-verified, so B5 stays `BLOCKED_PENDING_DESKTOP_EVIDENCE`.

- Model: `PowerBI/model.bim` (54 tables, 49 relationships, 490 measures, 6 calculated columns, parameters `pRootFolder` and `pPrimaryChannel`). Rebuilt by `scripts/build_model_bim.py`.
- Owner decisions applied 2026-10-10: Primary loads MT channel by default (`pPrimaryChannel`, `ALL` for every channel); FSN is eB2B (Chain Master row `Nykaa (FSN)`).
- Page contract: 11 tabs and 11 subviews map to 20 pages (`PowerBI/full_report_pages.json`, `PowerBI/docs/FullReportParity.md`). Status: 11 PARTIAL, 5 NO_SOURCE, 3 NO_MODEL_SOURCE, 1 DOCUMENTATION, 0 MODEL_ERROR. The 5 NO_SOURCE pages wait only on a TDP monthly file in `RawDataFolders/TDP_Monthly/`.
- 2026-10-11 changes: TRENDS maps to "Reliance Trends" in Power BI and in the HTML dashboard (`data.js` rebuilt from the tracked offtake CSVs; chain names such as DMart vs D-Mart still differ); four offtake chain aliases added; an in-house TDP article focus list (top 95% per chain and brand, new since Jan-26, new to a chain) is on the HTML TDP tab and Power BI page 10 (`scripts/build_tdp_focus_articles.py`, not Nielsen TDP); QuickSetup now includes Promo (query 46, DAX 15).
- B5 routes: Desktop runner first (`docs/evidence/B5_DESKTOP_QUICKSTART.md`); Power BI Service via ExecuteQueries accepted by the owner as an alternative (`scripts/b5_execute_queries.py`, untested on a real workspace); Pro-only research in `docs/evidence/B5_ALTERNATIVES.md`.
- 2026-10-17 (PR #338): query 41 gained layer P1b, which reads the owner-approved `SeedData/DIST/DistPrimaryContWeightsArticle.csv` for months after the ShipTo CSV ends (insert-only), so the Sep'26 split (Unmapped 104.81 L to about 0) reaches Power BI like the HTML. New query 66 + DAX 26 bring the Q3 FY27 chain targets (Primary basis) onto page 3. Static checks only; B5 is unchanged.
- 2026-12-27 (THE ONE FY RULE, rebuilt from main after PR #346 was found stale and conflicting): Power Query queries 10, 13, 14, 15 and 16 now derive `[FY Year]` from their month with `fnFYLabel` (query 11 already did), the Date Table end date rolls with `TODAY()` instead of a typed 2028, the dashboard Month dropdown offers only months that have data for the selected FY (`monthsByFY`), and `primary_offtake_gap_block()` builds one window per FY in `fyx_primary` (FY28 gets its own; `data.js` is unchanged today). Guards: `scripts/validate_fy_month_consistency.py`, `tests/test_fy_single_source.py`, `tests/test_gap_block_dynamic_fy.py`, `tests/test_month_follows_fy.js`. Still open: ten other queries still copy `[FY Year]` from their source (12 P&L, 31 Targets, 34, 43, 47, 51, 57, 59, 60, 61; the validator lists them); the target-year text in DAX (`"26-27"` in 03, 06, 08, 14) is still typed and pinned by `tests/test_powerbi_unit_contract.py`; no workflow runs `tests/test_*.js`, and four of them fail on main (`test_cm2_display_truthful`, `test_fy_same_period_guard`, `test_total_offtake_kpi_not_fabricated`, `test_unmapped_chain_visible`). Power BI changes have static checks only (no Desktop run).
- Open decisions and defects: `docs/evidence/powerbi_full_ledger.md` (D8 and D11 resolved 2026-10-11; D12, the promo period does not overlap the sell-out months, is the one decision still open).
- Next, on the Windows machine: follow `docs/evidence/POWERBI_DESKTOP_RUNBOOK.md` (compare the 20 local deletions, deploy `model.bim`, refresh, run the validation queries, run B5, publish a private draft).

## Completed Capabilities

- Data discovery layer (2026-09-13): `config/data_source_registry.yml` +
  `scripts/data_catalog.py` + `docs/DATA_AVAILABILITY_MATRIX.md` +
  `docs/DATA_LINEAGE.md`. Query this BEFORE concluding a metric/month is
  unavailable — it fixed a real case where Aug'25 Offtake was wrongly called
  missing (it's in `dashboard/data.js`'s pre-aggregated block, not the FY27+
  raw watch folder) and where Aug'26 chain-level Primary was computed with a
  naive groupby instead of the existing governed allocation tool
  (`scripts/aug26_data_readiness_gate.py`, now registered under BL-14 in
  `docs/BUSINESS_LOGIC_REGISTRY.md`). Two known gaps this pass did NOT
  resolve: Aug'26 Primary total has an unreconciled ~Rs2.1 Cr SOURCE_CONFLICT
  between two files (see `docs/DATA_LINEAGE.md`), and only Primary/Offtake/
  chain-allocation/category-mapping are catalogued so far — extend the
  registry the next time another metric's lineage is actually traced, don't
  pre-fill entries for ones that haven't been.
- Primary/Offtake baseline, FY27 coverage gate, like-for-like same-period YoY
- Target / Achievement % / Gap / Current + Required Run Rate (total, zone, chain)
- Month-on-Month view (auto-extends as months arrive)
- Account & Zone scorecard with config-driven RAG and an action per row
- Price-Volume-Mix at article grain (buckets reconcile to the exact delta)
- Chain mapping health + unmapped exception register
- Data readiness gate (8 layers), central config, canonical zone normalisation
- Emerging-brand rule (all brands except Mamaearth) — business-confirmed
- DMS/Massit consolidation, fenced to the incentive domain only
- Privacy boundary + regression tests; environment health check; resume recovery
- Knowledge base: 10 sourced articles + routing index, with a staleness gate
- Target scope reconciliation (KA-11) — 76% of the Rs 10,146.78 L gap traced to
  named causes; nothing scaled or allocated
- Employee actual attribution (KA-12) — Apr-Jul store actuals credited through the
  WoA sheet; all four role lines reconcile with a zero difference; no candidate
  identity is ever treated as approved
- Knowledge base extended to 16 articles (KA-11..KA-16) with router entries
- Governed incentive workbook `MT_Incentive_Working_FY27.xlsx` — 14 sheets, every
  sheet an Excel Table, calculated cells are formulas, blocked rows stay blocked
  and never read as zero. Restricted: written to `incentive_working/`, gitignored.

## Dashboard Enhancement Round (2026-09-16) — COMPLETE

Found via a deliberate tab-by-tab, sub-tab-by-sub-tab root-cause audit of
`dashboard/index.html` (requested specifically to find issues the 44-state
automated sweep would not catch on its own — it only asserts "no crash," not
"actually works"). One real bug + 7 proposed additions, all merged to `main`.
Each item was independently cross-checked against real numbers in Python
before commit — no fabricated figures. Unrelated to the incentive workbook /
V1 status above; does not change any Regression Baseline number.

| # | Item | PR | What |
|---|---|---|---|
| Fix | Reliance Brand Counter sub-view always empty | [#143](https://github.com/aswalsheshant-cell/mt-dashboard/pull/143) | Filter matched `Brand==='Reliance'` (never true — Reliance is a Chain, not a Brand); fixed to `Chain==='Reliance Retail'`. Recovered 32,505 real transactions, correct zone split. Write-up: `docs/CASE_STUDIES.md` CS-01 |
| #5 | Data Model doc | [#144](https://github.com/aswalsheshant-cell/mt-dashboard/pull/144) | `docs/DATA_MODEL.md` — names `detail_records` as the fact table in star-schema terms; flags `docs/DATA_JS_SCHEMA.md` as stale (not fixed — see below) |
| #6 | SQL cookbook | [#145](https://github.com/aswalsheshant-cell/mt-dashboard/pull/145) | `docs/mt_sql_cookbook.sql` — 3 queries verified against a real SQLite load of `detail_records` |
| #3 | Cumulative Rank & Running Total card | [#146](https://github.com/aswalsheshant-cell/mt-dashboard/pull/146) | Channel & Chain Performance → Primary Sales sub-view; cumulative % crosses 90% at Wellness Forever, matches SQL cookbook exactly |
| #1 | SKU NSV Volatility card | [#147](https://github.com/aswalsheshant-cell/mt-dashboard/pull/147) | Commercial Analytics tab; coefficient-of-variation ranking, min 3 months / ₹5L avg NSV to qualify |
| #2 | Promo Depth vs. Sell-Through correlation card | [#148](https://github.com/aswalsheshant-cell/mt-dashboard/pull/148) | Demand & S&OP Planning → Promotional Impact sub-view; Pearson r = -0.157 across 17 matched FY27 chains, labelled correlation-not-causation |
| #4 | Audit-confidence margin-of-error note | [#149](https://github.com/aswalsheshant-cell/mt-dashboard/pull/149) | Store Audit Scorecard; finite-population-corrected 95% CI (n=189 of N=426 → ±3.8pp), flags when below the governed minimum audit coverage % |
| #7 | Case study doc | [#150](https://github.com/aswalsheshant-cell/mt-dashboard/pull/150) | `docs/CASE_STUDIES.md` — full CS-01 write-up of the Reliance Brand Counter bug (problem → root cause → fix → verification → reusable methodology) |

**Not actioned this round, flagged as a real finding:** `docs/DATA_JS_SCHEMA.md`
is significantly stale — documents 14 `data.js` blocks vs. 30 real ones, and
lists wrong `detail_records` field names (e.g. `article_id` instead of the
real field) plus two blocks that don't exist (`release_gate_report`, `share`).
Not fixed in this round; a follow-up task if anyone picks it up next.

Validated: 2026-09-16 — full 44-state sweep clean after every merge; every
number quoted above was independently reproduced in Python against the live
`dashboard/data.js` before its commit, not just eyeballed in the browser.

### Follow-on: Article Classification card + 2 candidate methodologies (2026-09-17)

Business shared two supply-chain reference frameworks (Min-Max Inventory,
FMS/ABC/RIS classification) and an FP&A EBITDA-bridge example. Same
verify-before-build discipline as the round above:

- **Built and live:** `computeInventoryClassification()` / `inventoryClassificationSection()`
  in `dashboard/index.html`, Inventory & Supply Health → Demand-Supply Gap
  sub-view. Classifies every qualifying article on real NSV/frequency this
  period — Value (ABC, cumulative NSV share), Movement (FMS, share of months
  with a real sale), Demand pattern (RIS, coefficient of variation) — plus a
  suggested action per combination. Standard external convention, not a
  Honasa-specific rule; reuses the same per-article monthly-NSV aggregation
  `computeSkuVolatility()` already uses. Top row verified exactly against a
  fresh Python read of `data.js`: n=15 months, total ₹4,668.79L, CV 22.90%.
  44-state sweep: 0 failures, 0 JS errors.
- **Registered as candidate methodology, not built (blocked on real data):**
  Min-Max Inventory (see Blocked Capabilities, `forecast_stock_inventory` in
  the registry) and the EBITDA Bridge P&L waterfall (see Blocked
  Capabilities, `cm2_pl_expense_input` in the registry) — both share the
  same root cause as the existing CM2/stock-on-hand gaps, so building either
  for real today would mean fabricating a number a store, DC, or Finance
  reviewer could act on.

### Phase 2B — Canonical Financial Truth remediation, closed (2026-09-24/25)

`docs/PHASE_2B_FINANCIAL_CONSUMER_INVENTORY.md`'s full inventory (F1-F22 across two
discovery passes) is now fully resolved or explicitly closed with no action needed.
Regenerated `dashboard/data.js` from real raw source for the first time this session
(PR #209) — found and fixed two independent, pre-existing bugs along the way
(`--primary-only` never re-applying the `by_channel` correction; a chain-table
`every()`/`filter()` bug F14's own already-merged fix exposed). Follow-up pass (item
7 of the remediation order) fixed F19 (Reliance Brand Counter period-leakage — found
to be dormant/dead code, not live, correcting the original discovery agent's
severity call), F21 (Power BI P&L silently defaulting a missing month to a
fabricated 50% Gross Margin — now fails closed, plus a new release gate), and F17/
F15 (two more dormant hardcoded/fabricated-data landmines). PRs #209, #210, #211 —
full detail and evidence in the inventory doc itself, not duplicated here.

**What's left is a business input, not code:** Finance must supply the
Jun/Jul/Aug'26 `AssumptionTable.csv` rows (Required Business Inputs #7 above) —
enforced by a release gate now, so it can't be missed silently, but not something
this project can produce itself.

### Selective recovery from a closed branch — PR #14 (2026-09-25)

Branch `claude/offline-ai-data-analyst-iiincp` (last commit `aac1543`,
2026-07-24) holds useful work that never reached `main`:
[PR #14](https://github.com/aswalsheshant-cell/mt-dashboard/pull/14) was closed
without merge on 2026-08-23. The session behind it stopped on a usage-credit
limit, not on context compaction. The branch shares **no git history** with
current `main`, so it cannot be merged or cherry-picked as-is.

- **Status of the branch:** historical evidence only. Do not merge, rebase,
  modify or delete it. Nothing on it is approved production truth. Its own
  checkpoint file `ai-agent/SESSION_STATE.md` is stale (last updated 07-10;
  8 later commits are not reflected), and its "95 tests pass" claim has not
  been re-verified.
- **Recovered so far:** filter-value normalisation (the branch's `normVal`),
  rebuilt against current `main` — duplicate filter choices that differ only
  by case or spacing now collapse to one. On current data this affects Range
  (2 pairs) and Article (3 pairs); Zone/State have no variants today, so the
  original West/WEST case is preventive. Display/matching only — no record or
  total changes. Test: `tests/test_filter_value_normalisation.js`.
- **Candidates, not yet recovered — audit component by component
  (KEEP / REBUILD / ALREADY_REPLACED / OBSOLETE / BLOCKED) before any port:**
  offline AI analyst module (`scripts/ai_analyst/`), its Excel QC scanner
  (`xlsx_qc.py`), the AI Analyst dashboard tab, `scripts/audit_jun26_mapping.py`,
  `PowerBI/docs/Jun26_Onboarding_Execution_Log.md`.
- **AI Analyst (NL query engine, `ai_analyst/` package, 13th tab) — ARCHIVED
  as reference, 2026-09-25.** No verified business requirement for
  natural-language querying exists today: `docs/CANONICAL_METRIC_IMPLEMENTATION_PLAN.md`
  places an NL "AI Insight Agent" at Phase 9, gated on Phases 1–8 certified plus
  one full reporting cycle, and it may only consume certified measures, never
  compute them. Its old 95 passing tests are not a reason to port it. Revisit
  only if MT Leadership raises the need; then design fresh against the
  canonical engine. The Excel QC scanner was recovered separately (PR #218).
- **Not to be recovered:** the branch's Power BI DAX / Power Query changes —
  the current Power BI kit has moved past them. Compare only if a specific
  business rule is shown to be missing from current assets.
- **Blocked:** "METock" workbook QC — `BLOCKED_INPUT`, needs the source
  `.xlsx` (never in the repo). Does not block the rest of the recovery.

### Production certification — 2026-09-25 (main `a49e998`)

> Historical record as of this section's date. PR and blocker states below are
> not current -- see "Next Approved Task" and `config/project_state.yml`.

**Verdict: READY_WITH_GOVERNED_BLOCKERS.** Read the status lines separately —
they are not one "all green":

- Code, tests and deploy: **PASS** (details below).
- Canonical Financial Truth Gate (`canonical_gate_checks.py`, all eight checks):
  **PASS**.
- MT channel reconciliation control (`scripts/mt_channel_reconciliation.py`):
  **BLOCKED** (exit 2) — FY27 zone data contains Rs 11.64 Cr of non-MT primary.
  See CB-01. This control runs non-blocking in CI by design, which is why CI is
  green while this finding is open. No financial value was changed.
- Business-data readiness: **READY_WITH_GOVERNED_BLOCKERS** (CB-01 is the
  material one).

What remains is business input, owner decisions and PR housekeeping, each listed
below with an owner — none is an unexplained failure.

Recovery PRs merged, one approval each: #217 `a77b899` → #216 `54fa67d` →
#219 `50ec081` → #218 `a49e998`. Across all four, `dashboard/data.js`,
`config/`, `PowerBI/` and seed data are byte-identical to pre-recovery `8b5797d`.

Evidence (run on `a49e998`): `pytest tests/` 368 passed; `pytest scripts/` 389
passed (excl. `test_json_serialization.py`, see CB-02); `tests/canonical/` 100;
`answer_governance/` 60; every `canonical_gate_checks.py` gate PASS
(reconciliation, numeric-safety, governance, fallback-safety, unit-isolation,
missing-never-zero, availability-metadata, source-contracts);
`validate_historical_baseline.py`, `validate_promo_schema.py`,
`ci_validate_datajs.py` (7 baseline invariants) PASS; 18 JS test files 0
failing; 44-state sweep 0 failures / 0 JS errors; smoke test 7/7 governed
baselines. Post-merge CI on `main`: Validation & QC, CodeQL, Power BI Windows
CI, GitHub Pages deploy all success.

| ID | Blocker | Class | Evidence | Owner | Next action / exit condition |
|---|---|---|---|---|---|
| CB-01 | FY27 zone rollup in `data.js` carried Rs 11.64 Cr eB2B + SIS (non-MT) primary; Nykaa (FSN) billed via eB2B. **2026-10-01: MT Leadership (DA) decided 1 = MT-only, 2 = A (Nykaa under eB2B), 3 = B (restate FY26). 1 and 2 applied to FY27 (zones MT-only; control exit 0); 3 waits for a signed approval reference.** | BLOCKED_HUMAN_DECISION (Decision 3 sign-off only) | `scripts/mt_channel_reconciliation.py dashboard/data.js` → BLOCKED (exit 2); runs non-blocking in the Production Acceptance Gate by design. **Doc drift:** `docs/ISSUE_MT_CHANNEL_CONTAMINATION.md` says CLOSED — true for the July deck, not for the dashboard's zone rollup | MT Leadership (Nykaa treatment); MT Analytics (source file) | Supply full July-26 article-wise primary; decide Nykaa treatment; re-run check until exit 0, then make that CI step blocking |
| CB-02 | `scripts/test_json_serialization.py` cannot import `_cm2_provisional_state` | #159: MERGE_REQUIRED (owner approval). #158: BLOCKED_HUMAN_DECISION | Re-tested 2026-09-25 on `2f347e9`: #159 alone — `tests/` 368 passed (unchanged), own tests 10/10, file 16 failed/12 passed; #158 + #159 — file 28 passed, `scripts/` 427 passed, but `tests/` **1 failed**: #158 conflicts with main's `test_fm05_metadata_stripped.py::test_malformed_payload_falls_back_to_writing_unchanged` (main: write a malformed payload as-is; #158: refuse it). No data/config/Power BI change in any combination. Evidence on PR #158 | Repo owner | Approve #159; choose for #158: (1) adopt fail-closed and update the FM-05 test/register as a reviewed rule change, or (2) narrow #158 to keep write-as-is |
| CB-03 | METock workbook QC | BLOCKED_INPUT | Workbook never supplied; scanner ready (`scripts/xlsx_qc.py --allowed`) | Workbook owner | Supply the `.xlsx` |
| CB-04 | 9 open PRs share no history with `main`: #119, #129–#136 | BLOCKED_HUMAN_DECISION | `git merge-base` finds none (history rewritten after they opened, same as PR #14) | Repo owner | Per PR: close as superseded, or rebuild on `main` |
| CB-05 | 10 open PRs mergeable but unreviewed: #156, #158, #159, #160, #165, #168, #169, #170, #215 clean; #179 conflicts | BLOCKED_HUMAN_DECISION | `git merge-tree` against `a49e998`; 4–151 commits behind | Repo owner | Review in order: #215 (flagged CRITICAL), CB-02 pair, then the rest |
| CB-06 | FY27 incentive business inputs (Next Approved Task) | BLOCKED_HUMAN_DECISION | Unchanged by this work | MT Leadership / Finance | See Next Approved Task |
| CB-07 | ~~`main` has no branch protection~~ **Stale entry: `main` IS protected** | RESOLVED (entry was wrong when written) | Re-checked 2026-09-26 via the public rules API: ruleset `Protect main - MT Dashboard Production` (id 21630402) is Active on `refs/heads/main`, no bypass actors. It enforces: PR required (0 approvals, single collaborator; review threads must be resolved), required checks with branch up to date (`Analyze (javascript-typescript)`, `Analyze (python)`, `Validate Dashboard Data & Schema`, `Validate HTML Structure & Fixes`, `validate`, `Production Acceptance Gate`), force-push blocked, deletion blocked. Created and behaviour-tested by the owner on 2026-09-23 (`docs/MAIN_BRANCH_PROTECTION_AUDIT.md`). `github-advanced-security` is not a required check, so its outage (CB-09) does not block merges | Repo owner | None. Optional: add `Canonical Financial Truth Gate` to the required checks |
| CB-08 | Live GitHub Pages fetch from this container | BLOCKED_ENVIRONMENT | Egress proxy `connect_rejected`; Pages deploy workflow succeeded for every merge | — | Check the live URL from a browser |
| CB-09 | `github-advanced-security` intermittent `CAPIError 400 model not supported` | BLOCKED_ENVIRONMENT | Failed before scanning on some 25-Sep runs; later runs (#218) passed | GitHub | None; re-runs on next push |
| CB-10 | Skills that did not load or were unsafe (FM-27) | RESOLVED on branch `claude/skill-change-verification` (pending merge) | `github-qc-before-answer` renamed to `SKILL.md` with frontmatter and stale figures removed; 4 skills given descriptions; Codex copy synced; `dashboard-qa-sentinel` made read-only; `tests/unit/test_skill_layout.py` in `validate.yml`. `deep-research-solve` was never broken: `disable-model-invocation: true` makes it user-invoked (`/deep-research-solve`) by design | Repo owner | Approve the skills PR; decide whether the Channel & Chain view should show FY27 `Unmapped Chain` (Rs10.13 L) |

Deferred until the blockers above are dispositioned: recovery of the five
historical Claude chats (each checked against certified `main`, never trusted
from the chat), and any optional local-AI work (e.g. AMD/Lemonade) —
OPTIONAL_POST_CERTIFICATION.

### Closeout — 2026-09-26 (main `259135f`)

> Historical record as of this section's date. PR and blocker states below are
> not current -- see "Next Approved Task" and `config/project_state.yml`.

One fresh branch and one approval per PR; each merged only with the six required
checks green on the tested head and `main` identical to it afterwards.
`github-advanced-security` failed on every run with `CAPIError 400 The requested
model is not supported` (read in each log; not a required check -- CB-09).

| PR | Change | FM |
|---|---|---|
| #225 `4a63a39` | Power BI Windows CI no longer hides validation failures | FM-28 |
| #226 `f16b762` | Failed alert-feed load no longer reads "all healthy" | -- |
| #228 `83ef4bb` | Every browser test launches Chromium through `tests/browser_launch.js` | FM-29 |
| #230 `2c7825a` / #231 `4f85622` | PPTX hook and session banner truthful; ci-auto-fix never claims remediation | FM-30/31 |
| #232 `c8ba4aa` / #233 `a3c6c72` | CM2 "Not available" without expense (HTML and Power BI); DAX filter context keeps Month/FY | FM-32/33 |
| #234 `f3b9d64` | PQ 39 FY parser follows THE ONE FY RULE (FY28+) | FM-34 |
| #235 `4bfd90f` | SKU quadrants: no fabricated 45% margin | FM-35 |
| #236 `370cdf3` | Alert badge follows the feed; no page-wide overflow when zoomed | FM-36 |
| #237 `2e0f1e8` | Primary baseline figures reconciled by month window; cited script exists | FM-11 note |
| #238 `17b3f81` | Reliability skill's mandatory checks fail closed | FM-27 note |
| #239 `a39d55c` | `eval_harness.py` retired; required Windows validator not skippable | FM-28 note |
| #240 `c54a9bd` | QuickSetup files generated from PQ/DAX sources, `--check` in CI | FM-37 |
| #241 `259135f` | Comparison chart labels the prior FY with its own months | FM-38 |

Closed with evidence notes: issues #195, #200 (fixed by #199 / #204); PRs #131,
#132, #133, #156 (rebuilt as #225/#231/#230/#226), #160, #179 (outdated).

Certification blockers -- changes since 2026-09-25:

| ID | Update |
|---|---|
| CB-04 | #131, #132, #133 closed. #130, #135, #136 rebuilt and merged as #238, #240, #237 -- the old PRs can be closed as superseded (owner approval). #129 needs a fresh Node 24 pin audit (runners force Node-20 actions onto Node 24 since 2026-09-23); reading the upstream `actions/*` repos needs owner approval for read-only access. #134 is an owner policy decision. #119 stays gated on #120 (266-line owner register). |
| CB-05 | #156, #160, #179 closed; #215 merged (`4aad204`). #158/#159 no longer open. Still open, 135-160 commits behind: #165, #168, #169, #170 -- owner decides keep/rebuild/close. |
| CB-09 | Now fails on every run (not intermittent); still not a required check; issue #194. |
| CB-10 | RESOLVED -- merged in #222 (`624d779`). |

Open, owned elsewhere:
- **#229** MT Direct DN claims -- HOLD: code ready; data/business not (Nykaa/FSN, Tnsi, Jul/Aug completeness, MT_Spend, indirect claims, COGS/logistics).
- **Power BI Desktop runs** (no DAX/M engine in CI): CM2 cases `tests/powerbi/cm2_availability_cases.dax` (Cases 2–9 on the current model; Case 1 is superseded); FY parser `tests/powerbi/pq39_fy_parser_cases.pq` (`Failures` = 0 rows). **B5 exit condition is now FY parser + CM2 Cases 2–9 on the current model (2026-09-29, Case 9 added 2026-10-02); `BLOCKED_PENDING_DESKTOP_EVIDENCE` — see `docs/evidence/B5_RUN_SHEET.md`.**
- **Promo stack** (PQ 46 / DAX 15): excluded from QuickSetup -- reads tables no query builds and a one-month relative path; needs its own fix (owner decision).
- **Not-shown metrics** (Stock days, OSA/OOS, Promo ROI): need a stock-on-hand feed, a store audit at >=60% coverage for the reporting months, and promo spend per promo -- business inputs.
- **Three browser tests** (`test_sprint8_compliance_inventory.js`, `smoke_dashboard.js`, `test_smoke_dashboard_governed.js`) expect servers on ports 8000/8080 instead of `SWEEP_PORT`; they pass with those servers running.
- Issues **#120** (owner register), **#194** (GitHub). #113 closed by #244.

### Final certification — 2026-09-26 (main `154b370`)

> Historical record as of this section's date. PR and blocker states below are
> not current -- see "Next Approved Task" and `config/project_state.yml`.

**Verdict: READY_WITH_GOVERNED_BLOCKERS** (unchanged from 2026-09-25). Code,
tests, CI and deploy: **PASS**. What is left is business input and owner
decisions, each below with an owner; there is no unexplained failure.

Merged after the closeout table above, one approval each, `main` identical to the
tested head after every merge:

| PR | Change | FM |
|---|---|---|
| #242 `46738b4` | PROJECT_STATE and Failure-Mode Register reconciled with #225–#241 | -- |
| #243 `7f01f97` | All 86 action pins moved to verified Node 24 releases (3 old pins did not exist upstream) | FM-39 |
| #244 `154b370` | Issue #113: 876 lines of dead dashboard code removed; required gate's function check no longer false-passes | FM-28 note |

Evidence, all run fresh on `154b370`:

| Check | Result |
|---|---|
| `pytest tests/` | 441 passed, 26 skipped |
| `pytest scripts/` | 427 passed, 29 skipped (incl. `test_json_serialization.py` 28/28 -- CB-02 no longer reproduces) |
| `tests/canonical/` / `answer_governance/` | 100 passed / 60 passed |
| Canonical Financial Truth Gate, all 8 checks | PASS |
| `validate_historical_baseline.py`, `validate_promo_schema.py`, `ci_validate_datajs.py` (7 invariants, detail coverage 100%), `tests/validate_data_integrity.py` (10/10) | PASS |
| `reconcile_primary_baseline.py` | MATCH: FY26 Rs32,900.36 L; Apr'25-Jun'26 Rs46,560.34 L; Apr'25-Jul'26 Rs51,481.65 L |
| `mt_channel_reconciliation.py` | BLOCKED (exit 2), unchanged: Rs 11.64 Cr eB2B + SIS in FY27 zone rollup -- CB-01 |
| Browser tests (`tests/*.js`) | 26/26; sweep 44 states, 0 failing, 0 JS errors; 9 subviews x 4 FY + 12 legacy routes = 48 states, 0 failing |
| Power BI (`scripts/ci/test_powerbi_model.ps1`, pwsh 7) | all checks passed; Windows CI on `154b370` success |
| Drift | `data.js` byte-identical to `a49e998`, `259135f`, `46738b4`; `build_quicksetup.py --check` clean; `audit_action_pins.py` 0 pins off node24 |
| Post-merge CI on `154b370` | Pages deploy, Health Check, Validation & QC, Power BI Windows, Promo schema, CodeQL, UI Smoke -- all success |
| Deployed copy | `gh-pages` `87e244b` ("publish dashboard [154b370]"): 24/24 dashboard files byte-identical to `main` (live URL not reachable from the container -- CB-08) |

Blocker updates since the closeout table:

| ID | Update |
|---|---|
| CB-01 | Unchanged (Rs 11.64 Cr). Still needs full July-26 article-wise primary and the Nykaa treatment decision. |
| CB-02 | RESOLVED -- `scripts/test_json_serialization.py` 28/28 on `154b370`. |
| CB-04 | #129 rebuilt and merged as #243. #129, #130, #135, #136 are superseded by #243, #238, #240, #237 -- close on owner approval. #134 owner policy decision. #119 gated on #120. |
| CB-05 | #165, #168, #169, #170 still open and far behind `main` -- owner decides keep, rebuild or close. |
| CB-09 | Unchanged: `github-advanced-security` fails on every run with `CAPIError 400` (issue #194); not a required check. |

Open PRs (11): #229 HOLD (MT Direct DN claims, needs data and business answers);
#119 (gated on #120); #129, #130, #135, #136 (superseded); #134 (policy);
#165, #168, #169, #170 (owner decision). Open issues (2): #120, #194.

Manual, outside CI: Power BI Desktop runs of `tests/powerbi/cm2_availability_cases.dax`
and `tests/powerbi/pq39_fy_parser_cases.pq` -- B5 now requires the FY parser plus CM2 Cases 2–9
on the current model (2026-09-29; Case 9 added 2026-10-02), run per `docs/evidence/B5_RUN_SHEET.md`; `BLOCKED_PENDING_DESKTOP_EVIDENCE`.
Finance input: AssumptionTable Jun-Aug'26 rows (Required Business Inputs #7);
the Assumption Coverage Gate reports `BLOCKED_FINANCE_INPUT` until they arrive.

Still-dead dashboard code, left for a separate decision: `buildPrimary`,
`buildCategory`, `buildRelianceBC`, `monthUnsupportedNote`, `expBarH`,
`expDonut`, `expLine`, `exportMonthlyInsightPDF` (see `docs/VISUAL_REGISTRY.md`).

## Partial Capabilities

- Store-grain sales — dedup runs at chain level; store-grain chain offtake not in the build
- Employee attribution — actuals now credited through the WoA sheet, but 0 of 67 identities are approved so nothing is credited yet. 609 of 1,147 selling stores (mostly the D-Mart estate) have no WoA row at all — a scope question, not a mapping failure
- Focus Pack — EAN source registered (F1/F2); achievement not computed (EAN→brand map needed)
- WoA — working sheet available; the WoA formula itself is not stated

## Blocked Capabilities

| Capability | Blocked on |
|---|---|
| Incentive calculation | 4 of 5 mandatory inputs (see Required Business Inputs) |
| Persona reporting (KAM/RKAM/BDE) | Employee IDs on the WoA hierarchy |
| OSA / OOS | Store audit covers 44.4% of stores, wrong period (`compliance_metrics.json`'s audited chains — DMart/Reliance Retail/More Retail/Spencer's — only partly match the universe's own chain names, and DMart's audited door count (83) exceeds DMart's universe store count (24); the audit's chain grain is not the same as the commercial universe's). The universe-side contamination this QC also found (below) is now fixed. |
| Inventory days | No stock-on-hand feed. Min-Max Inventory formula (Min/Max/Order Qty) registered as a candidate methodology, ready to wire — see `forecast_stock_inventory` in `config/data_source_registry.yml`. Still needs: stock-on-hand extract, lead time per chain/distributor, confirmed safety-stock norm |
| EBITDA Bridge (P&L waterfall) | Same gap as CM2 (`cm2.has_expense_data = false`, only template rows in `PL_Expense_Input.csv`, see FM-01) — no real Employee Cost / Sales & Marketing / Other Opex split exists for any period. Bridge chart type + Variance→Driver→Impact→Action framework registered as a candidate methodology on `cm2_pl_expense_input` in `config/data_source_registry.yml`, ready to wire onto the existing P&L tab once Finance supplies real category-level expense actuals |

## Resolved (2026-09-14, business rules confirmed + root QC)

- **Profitability / margin** — standard cost confirmed as 14% of MRP (COGS) + 3% of MRP (logistics), applied to `detail_records` (`profitability_block()` in `build_dashboard_data.py`). FY-to-date: margin 60.68% of NSV. This is a standard-cost rate, not a per-article SAP COGS extract — CM2/P&L are unaffected, they keep their own separate basis.
- **NPD tracker** — redefined as demand-based, not master-join-based: an article-chain pair is NPD for the FY after its first-ever sale at that chain, when that first sale falls in calendar March (`npd_block()`). FY27: 140 article-chain pairs flagged. No join key to `PowerBI/SeedData/NPI_Master.csv` needed any more for this definition.
- **Universe chain-wise breakdown** — root-QC'd across the whole PowerBI SeedData folder (not just `UniverseMT.csv` alone). Found `universe.by_chain` summed to 415 of 426 stores because of two real bugs, both fixed in `universe_block()`: (a) a silent `[:20]` truncation with no disclosure (now discloses any excluded tail via an "Other" bucket + note, matching the existing `by_storetype`/`storetype_note` pattern), and (b) 18 of `UniverseMT.csv`'s 36 raw "Chain Name" values were actually Primary-billing Ship-To/DC codes for distributors, not chains — confirmed against `PowerBI/SeedData/Masters/ShipToMaster.csv`'s own governed `Primary Chain`/`Chains Served` columns (e.g. "G.V Enterprises" serves Apollo, D-Mart, Lulu and Pothys; it is not its own chain). 16 of those 18 are reassigned to their distributor's governed Primary Chain — cross-validated independently against `data/monthly/Aug26_primary_detailed.csv`'s "Customer Name.1" pooled-chain hints, which list nearly the same served-chain sets. The remaining 1 ("RRL-FOC-Sample") is now also resolved: ShipToMaster.csv carries a governed "Reliance Retail Limited-FOC" entry (Direct, Primary Chain = Reliance Retail) — the same entity type — so it folds into Reliance Retail too. Result: 16 real chains, reconciling exactly to all 426 stores, no truncation needed. `universe.n_chains`/`universe.chains` are now actually produced by code (previously an orphaned field with no producing path anywhere in the repo — any full rebuild would have silently dropped them). `config/baselines.json`'s `n_chains` invariant corrected 20 → 17 → 16 with the full justification recorded there (owner: MT Ops).
- **Chain-level Primary mapping** — was reported at 67.65% (stale, from an earlier Aug'26-only raw-invoice analysis run via `aug26_data_readiness_gate.py`). Added `--mapping-health-only` build mode to recompute `mapping_health` from the current, complete `detail_records` (already spans all 5 FY27 months) instead of that one-off snapshot. Real, current completeness: **FY26 99.99%, FY27 99.95%** — independently cross-checked by hand-summing `detail_records` directly. `chain_primary` readiness gate flips BLOCKED → PASS on real, verified evidence, not a relaxed threshold. Residual unmapped: ₹0.12 Cr (FY27) / ₹0.02 Cr (FY26), 10 named ship-to parties, itemized in `mapping_health.exceptions`.
- **Chain-allocation weights pipeline was silently broken** — `load_chain_allocation_weights()` looked only for `PowerBI/SeedData/DIST/ChainAllocationWeights.csv` (doesn't exist in this repo) with no fallback to the real, already-**Approved** `DistPrimaryContWeightsArticle.csv` sitting in the same folder (5 distributors × 4 months, real Cont% splits). Now falls back to it. While tracing this, found and fixed a genuinely more serious, separate bug: `scripts/allocate_dist_enhanced.py`'s Tier-3 fallback (used when neither explicit weights nor offtake evidence exist for a Dist. row) was **fabricating** a generic "typical Modern Trade distribution" split (DMart/Reliance/"Q-Comm"/"Others" — "Q-Comm" isn't even a chain this business sells through) that also only summed to 85%, silently losing 15% of every such row's value despite the function's own "zero revenue leakage" guarantee. Replaced with the same "Unmapped Chain" (100% of value, honestly tagged, zero leakage) pattern already used elsewhere in this repo — never invent a chain split for real money. Also found and fixed, via a new regression test: Tier 1 (explicit weights) would have crashed the instant it actually matched, because `load_chain_allocation_weights()`'s documented tuple-shaped output `(chain, fraction)` was never compatible with this function's dict-shaped `split["chain"]`/`split["weight"]` reads — a real bug that had simply never fired because Tier 1 had no real weights file to match against until this same pass. New tests: `tests/test_chain_allocation_no_fabrication.py` (6 tests).

## Required Business Inputs

1. ~~Incentive grade for 14 RKAM/NKAM/BA Lead employees~~ — **received**, all 14 valid.
   Residual: 5 rows hold `#N/A` (spreadsheet errors) and 4 are blank — 9 of 51 still unpayable
2. Employee IDs on the WoA hierarchy sheet — names are not a safe production key
3. Official targets — **RKAM target planning file received** (3,100 rows, FY27, all 12 months,
   at FY x Month x State x Chain x Brand x BDO/BDE x RKAM grain). Not yet usable: it totals
   ₹328.68 Cr against the ₹441.33 Cr business target (74.5%), and carries 16 chain/brand
   spelling variants. Needs a coverage explanation and normalisation before payout use
4. Target basis confirmation — Primary or Offtake (89.0% vs 109.8% achievement)
   **2026-10-17:** owner confirmed **Primary** basis for the Q3 FY27 (Oct–Dec) RKAM plan. Chain totals
   (new 12,499.4 L, earlier 10,565.2 L) are live as `targets_q3` on the Executive Cockpit. This does NOT set
   `analytics_config` `target.basis_confirmed_by`, so the incentive gate is unchanged. RKAM/NKAM-level
   targets stay in the restricted workbook until employee IDs are mapped.
5. Jul-26 DMS extract — completes the Apr–Jul incentive window
6. Business-rule confirmations C1–C6, payout caps, nested lower-is-better slab rule
7. Power BI P&L (`PowerBI/SeedData/Masters/AssumptionTable.csv`) — approved
   Gross Margin %/Trade Spend %/Visibility/Scheme Spend rows for Jun/Jul/Aug'26
   (real Primary/Offtake monthly data already exists for all three; only the
   Assumption Table itself is missing them). Unrelated to the incentive
   workbook — this is the Power BI trade-P&L build kit's own gap (F21,
   `docs/PHASE_2B_FINANCIAL_CONSUMER_INVENTORY.md`). Enforced by
   `scripts/check_assumption_coverage.py` / the "Assumption Coverage Gate"
   CI check (PR #211) — do not fabricate, interpolate, or estimate these

## Current Assumptions

| Assumption | Status |
|---|---|
| Target basis = Offtake | **ASSUMED** — matches the existing forecast convention, not confirmed |
| Zone / chain targets | **DERIVED** from prior-year same-period contribution |
| Emerging brands = all except Mamaearth | **CONFIRMED** by the business, 2026-09-11 |
| Slab values | **RECONCILED** — docx and Excel match 85/85, zero mismatches |

## Known Issues

- Slab master has no formulas; it is a rate card. Calculation logic must be built.
- 3 attrition slab rows: `Amount %` contradicts `Payout Amount` (label appears wrong).
- Payout caps and the BDE Q1-only top-up restriction are not encoded in the slab sheet.
- `unit_economics.nsv_per_unit` is degenerate (0.02 everywhere); PVM uses article Qty instead.
- 5 pre-existing ruff F541 findings in `build_dashboard_data.py` (cosmetic, untouched).
- (resolved) The two pytest-based test files no longer error on import —
  `scripts/setup_environment.sh` installs `requirements.txt`.

## Regression Baseline

Every change must leave these unchanged:

| Check | Expected |
|---|---|
| Primary NSV FY26 | ₹32,900.36 L |
| Offtake FY26 / FY27 | ₹31,119.87 L / ₹15,069.86 L |
| FY27 primary (article-level) | ₹22,239.59 L (was ₹18,581.29 L before 2026-09-13 -- intentional: Aug'26 was production-ingested that day, adding ₹36.58 Cr for a 5th month, Apr-Aug now vs. Apr-Jul before. Evidence: `docs/DATA_LINEAGE.md` Aug'26 reconciliation; not a frozen invariant in `config/baselines.json`, so this is documentation catching up to an intended change, not a baseline violation) |
| Active MT stores | 426 |
| FY27 target | ₹441.33 Cr |
| PVM reconciliation | PASS, variance 0.00 |
| Dashboard sweep | 44 states, 0 NaN/undefined, 0 JS errors |
| unittest suite | 66 pass, 1 skipped |
| Baseline invariants | 7/7 hold (`config/baselines.json`) |
| Fresh clone | dashboard reproduces fully: 44 states, 0 failures, 0 JS errors |
| Incentive workbook | 51 employees / 42 VALID grades / 85 slab rows / 3,124 target rows / 67 WoA rows / 267 actual rows; payout NOT CALCULATED |
| Target file (refreshed) | Rs 33,986.08 L; 77.0% of business target; gap 76% explained |
| Actual attribution | Rs 14,118.82 L Apr-Jul; all 4 role lines reconcile, difference 0 |

| pytest suite | 105 pass, 1 skipped |

Run: `./scripts/run_dashboard_sweep.sh tests/dashboard_sweep.js`, `python3 -m unittest discover tests`,
`python3 -m pytest tests -q`, `python3 scripts/ci_validate_datajs.py`,
`./scripts/environment_health_check.sh`

On a fresh VM, run `./scripts/setup_environment.sh` first (Python deps).

## Privacy Boundary

`dashboard/` publishes to GitHub Pages — everything in it is public.

| Class | Data | Where it may live |
|---|---|---|
| PUBLIC | Commercial aggregates, targets, PVM, scorecards | `dashboard/data.js` |
| CONFIDENTIAL | Employee names/IDs, DMS client identities | Outside the repo only |
| RESTRICTED_HR_FINANCE | Incentive slabs, grades, payouts | Excel / restricted Power BI only |

Enforced by `tests/test_published_assets_privacy.py`, `tests/test_incentive_workbook.py`
and `.gitignore`. The incentive workbook builder refuses to write into `dashboard/`.
DMS/Massit is **incentive-scope only** and must not appear in commercial reports.

## Environment Notes

Cloud environments are reclaimed after idle — that is expected and is not a
project fault. Measured at the last restart: 15.4 GB of 16 GB memory free, 29 GB
disk free, no stray processes. No resource pressure; no keep-alive workaround
is warranted or attempted.

On resume: the SessionStart hook prints repo state, resources, asset presence
and this file's next task. Verify restricted inputs are present before any
incentive work — never reconstruct them from memory.


## Repo clean-up 2026-10-04
Removed 14 superseded draft decks from the repo root (about 18 MB): the May26 leadership deck, `MT_Jul26_Honasa_Final` and `Finalv13` to `Finalv19`, `Updated_v18`, `Honasa_Enriched`, `MT_July26_offtake_analysis_V22`, `MT_Jul26_CommandCenter` and `MT_Jul26_Enriched_Command_Centre`.
Kept the latest of each family (`Finalv20`, `offtake_analysis_V23`, `July_MT_Command_Centre_REWORKED`) and the one-pager files used by `generate_ppt.yml`. The old files stay in Git history (restore with `git checkout <commit> -- <file>`). Note: GitHub's repo size does not shrink until history is rewritten, which needs explicit approval.

## Branch `claude/nielsen-ms-both-categories` (PR #300) — status 2026-10-08
The freeze was lifted on 2026-10-08 (#301). PR #300 includes the #281 commit and is merged once its required checks are green; after that the items below are on `main` and the live site.
- **Done and tested (794 passed, 27 skipped; 44-state sweep 0 failing):** Nielsen Cuts and Chain Share tabs; Aug-26 offtake refresh (FY27 18,971.69 L; FY25/FY26 unchanged, FY26 31,119.87 L); FY26 store-level offtake cleaned and linked (`scripts/clean_offtake_fy26_store_article.py`); store master, zone rules and visit-city workbook; **State, Pack & Store Type** sub-view (LFL / NFL New / NFL Restarted / Lost, zone / brand / sub-category sales, store movers with 3+ months rule); **TDP & Distribution** sub-view (real TDP file not supplied: shows the file needed plus an in-house distribution view labelled "not TDP"); Power BI queries 53-61, DAX 16-20, 15 design previews (`docs/images`, plan in `docs/POWERBI_DYNAMIC_DASHBOARD_BUILD.md`).
- **Not done, owner or environment dependent:** B1 decision 3 sign-off; B2 266-line register; B3 Finance scope; B4 AssumptionTable; **B5 Power BI Desktop session** (also needed to build the 15 pages and run the new DAX); B6 incentive decisions; TDP file from Nielsen (`tdp_monthly`, MISSING); Reliance Retail store-level last year; `github-advanced-security` red (Copilot quota, issue #194).
- **Merged:** #301 (freeze lift), then #300 (includes #281). Run `scripts/build_store_cuts.py`, `build_tdp.py`, `build_tdp_inhouse.py` monthly after the offtake refresh.

## Owner approval record — 2026-10-08
The repo owner (GitHub `aswalsheshant-cell`, role: repo owner and MT Channel Analyst Lead) confirmed in the working session on 2026-10-08 that this is a personal project and that **no hierarchy sign-off (MT Leadership, Finance, HR) is required**; all pending approval gates are approved by the owner. Recorded as the approval reference for:
- **CB-01 Decision 3** (restate FY26 on the MT basis, 30,684.99 L): approved by the owner. Applied in its own PR from `main` (not on the Nielsen branch).
- **Feature freeze (from `f960e1f`)**: lifted by the owner; PRs #281 and #300 may merge.
- **Limits of this approval:** an approval does not supply data or decisions that do not exist. These still need real content and are NOT filled in by the agent: B2 (the 266 mapping decisions), B3 (Finance DN register and cost scope), B4 (AssumptionTable values per month), B6 (incentive targets, caps, proration), B5 (a Power BI Desktop run) and the TDP file. Each stays open until the owner supplies the content (or states the value to use), then it is recorded here with this date.

## Feature freeze lifted — 2026-10-08
The repo owner (GitHub `aswalsheshant-cell`, repo owner and MT Channel Analyst Lead) lifted the feature freeze on 2026-10-08. This is a personal project and no hierarchy sign-off is required; the owner's confirmation in the working session is the approval reference. `config/project_state.yml` now has `feature_freeze.active: false`, so `scripts/check_pr_scope.py` passes every PR (the declaration is optional). The open blockers B1 to B6 stay open until their content exists (see `docs/COMPLETION_BLOCKER_PACK.md`); lifting the freeze does not close them.

## CB-01 Decision 3 applied — FY26 Primary restated on the MT basis (2026-10-08)
Approved by the repo owner (see "Owner approval record"). `scripts/restate_fy26_mt.py` patches ONLY the `primary` block of `dashboard/data.js` from the tracked article-level FY'25-26 files:
- `primary.nsv_fy26` 32,900.36 L (all channels) -> **30,684.99 L (MT)**, tied to `detail_meta.channel_totals.FY26.MT`. The all-channel numbers are kept in `primary.fy26_all_channel`; the removed non-MT (2,215.37 L: EB2B 1,965.20 + SIS 250.17) is in `primary.non_mt_fy26`; `by_channel` is unchanged.
- `monthly_fy26`, `by_zone`, `by_brand` restated; the 8 wholly non-MT chains (Nykaa (FSN), Shoppers Stop, Azorte, Eremedium, Lifestyle, Ascent Wellness, Broadway, Today's Basket) left `by_chain` (45 -> 37). Every dimension ties to 30,684.99 (+/- 0.1 L).
- Not restated: `mrp_fy26` (labelled all-channel; no exact MT split); CM2 (B3 owns it); `dashboard/enriched_metrics.json` (a stale August sidecar, regenerate separately). MT zones come from the article-level rows via the confirmed customer-code zone mapping (Chhattisgarh and Vidarbha in Central, one UP customer in North): West 7,876.25, Central 1,877.87, North 6,043.97. The all-channel workbook zones stay in `primary.fy26_all_channel`.
- Pins updated: `config/baselines.json` (`primary_nsv_fy26` = 30,684.99; new `primary_nsv_fy26_all_channel` = 32,900.36), `tests/validate_data_integrity.py` (37 chains, 30,684.99), `answer_governance/test_governance.py`, `scripts/refresh_dashboard.sh`, golden question BQ-06, CLAUDE.md. FY25 and FY27 blocks, Offtake and every other block are unchanged. Regression test: `tests/test_fy26_mt_restatement.py`.
- Still open for B1: make the `mt_channel_reconciliation.py` CI step blocking (separate PR).
