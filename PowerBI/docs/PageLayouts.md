# Page Layouts — All 18 Pages

How to read this: each page lists its **slicers** (always a row across the top),
its **visuals** with the exact **fields/measures** to drop in, and a suggested
grid placement. Canvas = 1280×720 (16:9). Theme = `HonasaMT_Theme.json`.
Colour rules: positive **#2D9B7F**, negative **#C0392B**, neutral **#7F8C8D**,
background **#FAF7F2**, text **#1F2933**. Use the `MoM Arrow` / `Growth Colour`
measures for conditional formatting. Numbers in **Lacs / Cr** (use `NSV Label`).

Global slicer row (reuse on most pages, sync via View ▸ Sync slicers):
`Month` · `Chain` · `Zone` · `State` · `Brand` · `Category` · `Sub-category` · `Article` · `Data Source Name`

**Multi-select on every slicer:** Format pane ▸ *Slicer settings ▸ Selection* —
set **"Multi-select with CTRL" = Off** (so plain clicks add/remove values, no
Ctrl needed) and **"Show 'Select all'" = On**. This matches the HTML
dashboard's multi-select filter bar (values within one slicer OR together;
different slicers AND together). FY26-27 actuals (Apr'26+) flow automatically
here — `Fact Primary Article` relates to the Date Table at day/month grain,
so FY27 months appear in slicers/visuals as soon as the monthly CSVs are
dropped in (no FY gating like the HTML dashboard's pre-aggregated blocks).

---

## **Web Dashboard Consolidation Alignment (v1.1.0)**

**Phase 1 tab consolidation (15 → 13 tabs):** The HTML dashboard has consolidated
multiple single-view tabs into responsive, multi-sub-view consolidated tabs. Power BI
pages listed below are grouped to match web dashboard consolidation for consistency:

| Web Dashboard Consolidated Tab | Power BI Pages | Sub-Views / Visuals | Slicer Sync Behavior |
|---|---|---|---|
| **Executive Cockpit** | Pages 1, 9, 10 | KPI cards + insights + trends | Month (single), Zone, Brand filters apply to all charts |
| **Channel & Chain Performance** | Pages 2B, 3, 6, 7 | Primary Sales, Category Mix, Reliance Counter (toggles) | Global filters (Month, Chain, Zone, Brand) apply to all 3 sub-views; switching sub-views preserves filter state |
| **Inventory & Supply Health** | Pages 2, 8 | Offtake Velocity, Demand-Supply Gap, Store Coverage (toggles) | Chain, Zone multi-select filters apply to all sub-views; DOI watchlist updates with store-level drill-down |
| **Demand & S&OP Planning** | Pages 5, 6, 9 | Demand Forecast, Promotional Impact, Competitive Landscape (toggles) | Month range + Level toggles (Zone/Channel/Category) persist across sub-views; Trade spend ROI measures tied to actual promotion calendar |
| **P&L & Profitability** | Pages 4 | Chain P&L, CM2, TOT%, Expense tracking | Chain + Brand filters; CM2 updates with expense file refresh |
| **Performance & Comparison** | Page 10 (TDP) | Growth driver quadrants, Sales per TDP benchmarks | TDP Level toggle (Brand/Category/Chain/Zone); drill-down via Product/Geography hierarchies |
| **Commercial Analytics** | Page 11 (Raw Export) | Raw data export view with all dimensions | Full global slicer row; export-friendly table format |

**Sub-view filter synchronization (Channel & Chain Performance example):**
When a user switches between Primary Sales / Category Mix / Reliance Counter sub-views,
the global filters (Chain, Zone, Brand, Month) persist across all three sub-views.
The Power BI equivalent is achieved via **View ▸ Sync slicers** — select all pages
(2B, 3, 6, 7) and confirm they are bound to the same slicer group; filter state
automatically carries across page switches.

**Export & data labels:** every page should get a small text box (bottom-right,
matches the filter-summary convention above) reading *"Use File ▸ Export ▸ PDF
to download this page with current filters applied."* Turn on data labels for
every bar/column/line/donut visual and use the `*_Value Label` / `*_Qty Label`
measures from `DAX/11_ExportDisplay_Measures.dax` for ₹ L/Cr and Qty Cr/L text
— full walkthrough in `docs/ExportAndVisualSettings.md`.

---

## Page 1 — Executive Summary
**Slicers:** Month (single-select, default = latest), Zone, Brand.

**KPI cards (top row, 8 cards):**
| Card | Measure |
|---|---|
| Latest Month Offtake NSV | `Latest Month NSV` (label `NSV Label`) |
| Latest Month Primary NSV | `Total Primary NSV` |
| Previous Month NSV | `Previous Month NSV` |
| MoM Growth % | `MoM Growth %` (arrow via `MoM Arrow`) |
| YoY Growth % | `YoY Growth %` |
| L3M Average | `L3M Average Sales` |
| Growth vs L3M | `Growth vs L3M %` |
| Forecast vs Actual | `Forecast vs Actual %` |

**Target on both bases** (matches the HTML "Same target, other measure" card; DAX 24, not Desktop-verified).
Offtake headline = `Target PTD`, `Achievement %`, `Gap to Target`, `Required Run Rate`, `Run Rate Status`.
Primary (all-channel gross billing) = `Primary Target PTD`, `Primary Actual PTD`, `Primary Achievement %`,
`Primary Gap to Target`, `Primary Current Run Rate`, `Primary Required Run Rate`, `Primary Run Rate Status`.
Show both side by side; the company target file does not name its basis.

**Second KPI row (7 cards):** Primary vs Offtake Gap (`Primary vs Offtake Gap`),
Top Growing Chain (`Top Growing Chain`), Top Declining Chain (`Top Declining Chain`),
Top Growing Brand (`Top Growing Brand`), Top Growing Category (`Top Growing Category`),
Market Share MoM (`Market Share BPS Change` → `MS BPS Label`), TDP Growth (`TDP MoM Growth %`),
Sales per TDP (`Sales per TDP`).

**Charts:**
- **Monthly NSV trend** (line/column combo): Axis `Date Table[Month]`, values
  `NSV` + `Final Forecast` (forecast dashed). Left half, mid.
- **Top-3 Chain NSV trend** (line): Axis `Month`, Legend `Chain` (Top N filter = 3
  by `NSV`), value `NSV`. Right half, mid.
- **Brand contribution** (donut): Legend `Brand`, value `NSV`, show `Contribution %`.
- **Insight box** (text/card): use `Top Growing Chain`, `Profitability Flag`,
  `Share Gain Flag`, `Growth Driver` to auto-write 2–3 lines.

---

## Page 2 — Primary vs Offtake Overview
**Slicers:** full global row.

**Visuals:**
- **Monthly Primary vs Offtake trend** (line): Axis `Month`, values
  `Total Primary NSV`, `Total Offtake NSV`.
- **Primary vs Offtake Gap** (column): Axis `Month`, value `Primary vs Offtake Gap`
  (colour by sign via `Growth Colour`).
- **Chain-wise P vs O** (clustered bar): Axis `Chain`, values Primary & Offtake NSV.
- **Brand-wise P vs O** (clustered bar): Axis `Brand`.
- **Zone-wise P vs O** (clustered bar): Axis `Zone` (sorted by Zone Sort Order).
- **Category-wise P vs O** (clustered bar): Axis `Category`.
- KPI cards: `Primary vs Offtake Gap`, `Primary vs Offtake Gap %`.

---

## Page 2B — Ship-to Primary Allocation
**Slicers:** Month, Chain, Brand, Zone, State, Ship To Name, Direct/Distributor.
> Primary is driven onto chains by the **secondary/offtake contribution %**,
> month-on-month, from `Primary Allocation Map` (+ optional manual override).
> Measures in `07_PrimaryAllocation_Measures.dax`.

**KPI cards:** `Ship-to Primary NSV` (`Ship-to Primary NSV Label`),
`Secondary Offtake NSV`, `Allocated Primary vs Offtake Gap`,
`Primary to Offtake Ratio`, `Ship-to Primary MoM %`, `Ship-to Primary YoY %`,
`Allocation Health Check` (should be 0).

**Visuals:**
- **Primary (allocated) vs Offtake trend** (line): Axis `Month`,
  `Ship-to Primary NSV` + `Secondary Offtake NSV`.
- **Chain-wise allocated primary** (bar): Axis `Chain` × `Ship-to Primary NSV`,
  data label `Primary to Offtake Ratio`.
- **Distributor split** (stacked bar / sankey-style matrix): rows `Ship To Name`
  (Distributors), columns `Chain`, value `Ship-to Primary NSV`, with
  `Primary Allocation Cont%` as a tooltip — shows how each distributor's primary
  splits across chains.
- **Direct vs Distributor mix** (donut): Legend `Direct/Distributor` × primary NSV.
- **Brand × Chain allocated primary** (matrix): rows `Brand`, cols `Chain`.

**Allocation table** (Month × Ship To Name × Chain × Brand):
`Month`, `Ship To Name`, `Direct/Distributor`, `Chain`, `Brand`,
`Ship-to Primary NSV`, `Secondary Offtake NSV`, `Primary Allocation Cont%`,
`Allocated Primary vs Offtake Gap`, `Ship-to Primary MoM %`. (Add `Article Code`,
`EAN Code`, Qty once the feed carries them — measures already support it via
`Ship-to Primary NSV (Active Articles)`, which keeps articles with offtake in the
current **or previous** month.)

**Unmapped chain queue** (DAX 24, not Desktop-verified): table `Ship To Name` x `Unmapped Chain NSV INR`,
`Unmapped Chain NSV % of Primary`, with cards `Unmapped Chain Ship-tos` and `Unmapped Chain Status`. Rows that still
fall to Unmapped Chain are the ones waiting on an owner mapping or Cont% split. Primary stays gross.

---

## Page 3 — Chain Performance
**Slicers:** Month, Zone, Brand, Category.
**Drill:** put the **Geography** hierarchy (Zone → State → Chain → Store,
`DataModel.md` § Hierarchies) on the treemap/bar axis instead of the bare
`Chain` field to get native drill-down/up arrows (Zone → State → Chain → Store).

**Visuals:**
- **Chain NSV contribution** (treemap/bar): `Chain` × `NSV`, label `Contribution %`.
- **Chain MoM growth** (bar): `Chain` × `MoM Growth %`, `Growth Colour`.
- **Chain YoY growth** (bar): `Chain` × `YoY Growth %`.
- **Top 10 chains by NSV** (bar, Top N=10 by `NSV`).
- **Bottom / declining chains** (bar, Bottom N by `MoM Growth %`).
- **Chain P vs O gap** (bar): `Chain` × `Primary vs Offtake Gap`.
- **Chain L3M trend** (line): Axis `Month`, Legend `Chain`, value `NSV`.

**Table** (one row per chain): `Chain`, `Latest Month NSV`, `Previous Month NSV`,
`MoM Growth %`, `Last Year Same Month NSV`, `YoY Growth %`, `Contribution %`,
`L3M Average Sales`, `Growth vs L3M %`, `Primary vs Offtake Gap`,
`Forecast vs Actual %`. Conditional-format growth columns with `Growth Colour`.

**Chain scorecard** (DAX 24): add `Primary LFL Growth %` with `Scorecard Growth RAG` (Green >= 0%, Amber >= -5%, Red below) and
`Scorecard Achievement RAG` to the chain table as conditional-format columns. Chain targets are not business-set, so
achievement shows "No target" for chains without one.

**Q3 FY27 target block** (Primary basis, owner-confirmed 2026-10-17; table `Q3 Chain Target`, query 66, DAX 26):
cards `Q3 New Target Rs L`, `Q3 Old Target Rs L`, `Q3 Plan Uplift %`; table `Chain`,
`Q3 Old Target Rs L`, `Q3 New Target Rs L`, `Q2 Primary Rs L (Jul-Sep26)`, `Q3 Target Step-Up %`
(text fallback `Q3 Target Step-Up Text`). Rmt is mapped to Sancus (RMT) (owner 2026-10-17). Chains Others and Spar have no Primary chain of that
name and show blank. RKAM/NKAM-level targets are not in the model (employee IDs not mapped).

---

## Page 4 — Chain-wise P&L
**Slicers:** Month, Chain, Brand, Category.
> P&L is computed actuals-first, else from the **Assumption Table** (editable).

**KPI cards:** `Gross Sales`, `Net Sales`, `Gross Margin`, `Gross Margin %`,
`Trade Spend`, `Visibility Spend`, `Scheme Spend`, `Total Spend`,
`Spend % of NSV`, `Contribution Margin`, `CM %`, `Total Primary NSV`,
`Total Offtake NSV`, `Primary vs Offtake Gap`, `Forecast vs Actual %`.

- **Assumption status banner** (card/text box, place directly above the KPI
  row so it's seen before the numbers below it): `[Assumption Status]` —
  reads "OK" (green) for a month with an approved Assumption Table row, or
  the full "ASSUMPTION_MISSING — FINANCE_INPUT_REQUIRED: ..." text (red) for
  a month with none. When it reads ASSUMPTION_MISSING, `Gross Margin`,
  `Trade Spend`, `Total Spend`, `Contribution Margin` and `CM %` for that
  month are genuinely BLANK on every card/visual above and in the P&L table
  below — not zero, not the prior month's figure — per F21
  (`docs/PHASE_2B_FINANCIAL_CONSUMER_INVENTORY.md`). Conditional-format the
  card background off `[_Assumption Available]`, the same pattern as the TOT
  Status Banner below. `scripts/check_assumption_coverage.py` fails the
  build before a missing month reaches this report at all — this card is
  the in-report confirmation of the same fact, not a substitute for it.

**Visuals:**
- **Chain NSV vs CM %** (combo): Axis `Chain`, column `NSV`, line `CM %`.
- **Chain spend %** (stacked bar): `Chain` × Trade/Visibility/Scheme spend.
- **Chain contribution margin** (bar): `Chain` × `Contribution Margin`.
- **Chain visibility spend** / **trade spend** (bars).
- **Profitability ranking** (bar): `Chain` sorted by `Contribution Margin`,
  data label `Chain CM Rank`, colour by `Profitability Flag`.
- **P&L table:** `Chain`, `Total Primary NSV`, `Total Offtake NSV`, `Gross Sales`,
  `Net Sales`, `Gross Margin`, `Trade Spend`, `Visibility Spend`, `Scheme Spend`,
  `Total Spend`, `Contribution Margin`, `CM %`, `Spend % of NSV`, `MoM Growth %`,
  `Forecast vs Actual %`, `Profitability Flag`.

**TOT% (Trade Offer Terms % / On-Invoice Margin Pass-on %) section** — separate
source (`Fact Primary Article`, FY26-FY27) from the P&L table above; measures
in `DAX/12_TOT_Measures.dax`. **Setup note:** that file's `TOT Method` /
`TOT Pass-on Value` are calculated COLUMNS on `Fact Primary Article`, not
measures — add them via Table tools ▸ New column before adding the rest of
the file's measures to `_Measures` (see `README.md` step 8).
- **Status banner** (card/text box): `[TOT Status Banner]` — dynamically
  reads either "TOT% sourced from actual Primary file data..." (green, when
  the GST rate table wasn't needed) or "Partially provisional: N% of MRP
  relies on the GST rate table fallback..." (amber) depending on
  `[TOT Fallback Pct of MRP]`. Conditional-format the card background off the
  same measure so it visually matches the HTML dashboard's dynamic banner.
- **TOT% by chain** (bar): `Chain` × `TOT %`.
- **TOT% detail table:** `Chain`, `Total Primary Article MRP`, `Total Primary
  Article NSV`, `TOT Tax`, `TOT %`, `On-Invoice Margin Pass-on Value`. Add
  `MoM TOT Delta pp` and `Incremental Pass-on Impact` cards for the latest month.
- **TOT% source QC summary** (card row or small table, the same 6 metrics as
  the HTML dashboard's P&L tab QC panel): `[TOT Rows Avg Tot]` (Rows using
  Source TOT%), `[TOT Rows Tax Calc]` (Rows calculated using Actual Tax
  Amount), `[TOT Rows GST Fallback]` (Rows using GST Rate Table fallback),
  `[TOT Fallback Pct of MRP]`, `[TOT %]` (Blended TOT%), `[TOT Rows Invalid]`
  (Rows blank/invalid).
- **GST rate QC table** (table visual, bound directly to `GST Rate QC Table`):
  `Category`, `HSN_Code`, `Pre_GST_Rate_Pct`, `Post_GST_Rate_Pct`,
  `Effective_From`, `Confidence`, `Finance_Approved`, `Impact_on_TOT_pct` —
  the same Finance/Tax sign-off sheet shown on the HTML dashboard's P&L tab.
  Conditional-format `Finance_Approved` (green "Yes" / red "No" / grey
  "Pending") and sort by `Impact_on_TOT_pct` descending so the highest-
  materiality LOW-confidence rows surface first. Note in a text box that this
  table is FALLBACK ONLY — it drives TOT% only for the row count shown in
  `[TOT Rows GST Fallback]` above, not the whole dataset.
- Add a text box with the same methodology/assumption caveat shown on the HTML
  dashboard's P&L tab: 3-tier priority (Avg TOT → Primary Tax Amount → GST
  rate table), default GST cutover = `[GST Cutover Date]` (editable,
  `GST_Config.csv`, default 2025-09-22 = GST Council's confirmed GST 2.0
  effective date).
- For Pack Size / Category-level TOT% (matches the HTML dashboard's Pack Size
  export columns), build the same table/matrix on Page 7 with `Pack Size` (or
  `Category`) in place of `Chain` — `TOT %` aggregates correctly at whatever
  grain the visual groups by (weighted by MRP, not a simple average).

**P&L / CM2 (Contribution Margin 2) section** — measures in
`DAX/13_CM2_Measures.dax`. **Setup note:** that file's `Resolved Chain` /
`Resolved Brand` / `Resolved Category` / `Bad Brand Or Category` are
calculated COLUMNS on `PL Expense Input`, not measures — add query
`40_CustCode_Chain_Map.pq` first, then those columns, before adding the
rest of the file's measures to `_Measures` (see `README.md` step 8).
- **KPI cards:** `[Total Primary Article NSV]` (labelled "NSV"), `[On-Invoice
  Margin Pass-on Value]` (TOT Value), `[TOT %]`, `[Total P&L Expense]`,
  `[Expense % of NSV]`, `[CM2 Value]`, `[CM2 %]`, `[MoM CM2 Change]`.
- **No-expense-data note** (conditional text box, e.g. bound to
  `ISBLANK ( [Total P&L Expense] )`): "No expense data loaded yet — CM2 is
  shown blank (not available). Populate PL_Expense_Input.csv with real monthly
  P&L expenses to see actual CM2." (`[CM2 Value]` and the chain/brand/category
  CM2 measures return BLANK, never NSV, when no expense is loaded -- FM-33.)
- **Chain-wise CM2** (bar or table): `Chain` × `[Chain-wise CM2]` /
  `[Chain-wise CM2 %]`.
- **Brand-wise CM2** / **Category-wise CM2**: same pattern with `Brand` /
  `Category` from `Fact Primary Article`, using `[Brand-wise CM2]` /
  `[Category-wise CM2]` respectively.
- **Expense Head-wise contribution** (table/bar, bound to `PL Expense Input`):
  `Expense Head` × `[Expense Head Amount]`.
- **P&L Expense QC summary** (small table, same metrics as the HTML
  dashboard's P&L tab QC panel): `[Total Expense Amount Loaded]`,
  `[Total P&L Expense (Mapped)]`, `[Total P&L Expense (Unmapped)]`,
  `[Unmapped Chain Or Customer Rows]`, `[Unmapped Brand Or Category Rows]`,
  `[Blank Month Rows]`, `[Blank Expense Head Rows]`, `[Duplicate Expense Rows]`.
- Add a text box: "Expenses are never hardcoded — maintained month-on-month
  in `PL_Expense_Input.csv` (Customer Code matched first, Chain name
  fallback). Edit that file and refresh to update CM2 dashboard-wide."

---

## Page 5 — Forecast Dashboard  *(TY-target driven)*
**Slicers:** Forecast level toggle (Chain/Zone/Brand/Category/Sales Person via a
field-parameter), Month range.
> **FY27 Forecast = the TY target file** (`Targets`, FY 26-27), NOT an FY26 uplift.
> Each month's target is allocated to Chain/Zone/Brand/Category/Sales Person by
> that dimension's **FY26 actual-offtake share**, so every breakdown sums exactly
> to the TY target total (₹441.33 Cr). Unmapped records are **shown as "Unmapped",
> never dropped.** Measures: `03_Forecast_Measures.dax`, `08_ForecastQC_Measures.dax`.

**KPI cards:** `FY26 Actual Offtake (Cr)`, `TY Target (Cr)` (= `FY27 Forecast (Cr)`),
`Gap vs FY26`, `Required Growth %`, `QC Mapping Coverage %`, `QC Tie-Out`.

**Visuals:**
- **Monthly forecast trend** (line/combo): Axis `Month`, `FY27 Forecast`
  (= TY target) vs `FY26 Actual Offtake`; add `Actual or Forecast` once FY27
  actuals land.
- **Chain-wise forecast** (bar): Axis fact `Chain` × `FY27 Forecast`, with an
  **Unmapped** bar driven by `Forecast - Unmapped`.
- **Zone-wise forecast** (bar): Axis `Zone` (Zone Sort Order) × `FY27 Forecast`.
- **Sales person ownership** (bar/table): Axis `Sales Person` ×
  `SO Forecast (Owned Target)`, with stores lacking an owner rolled into
  **Unmapped** (`QC Unmapped SO Stores`).
- **Gap vs FY26** (bar): dimension × `Gap vs FY26`, label `Required Growth %`.

**Forecast table:** `Month`, `Chain`, `Zone`, `Brand`, `Category`, `Sales Person`,
`FY26 Actual Offtake`, `FY27 Forecast`, `Gap vs FY26`, `Required Growth %`,
`Forecast Accuracy %` (blank until FY27 actuals exist).

**Forecast QC block** (table/cards, `08_ForecastQC_Measures.dax`):
`QC TY Target Total`, `QC Dashboard Forecast Total`, `QC Variance`,
`QC Variance %`, `QC Tie-Out`, `QC Mapping Coverage %`, `QC SO Coverage %`,
`QC Unmapped Chains` + `QC Unmapped Chain Names`, `QC Unmapped SO Stores` +
`QC Orphan Sales Persons`, `QC Missing Month Mapping`, `QC Missing Brand Mapping`,
`QC Missing Category Mapping`. **Variance must read ~0** (forecast ties to TY target).

---

## Page 6 — Brand & Category Deep Dive
**Slicers:** Month, Zone, Chain.

**Visuals:**
- **Brand contribution %** (donut): `Brand` × `NSV`, `Contribution %`.
- **Category contribution %** (donut): `Category`.
- **Brand × Category matrix:** rows `Brand`, columns `Category`, value `NSV`
  + `MoM Growth %`, heat-map background.
- **Monthly brand trend** (line): Axis `Month`, Legend `Brand`.
- **Top growing / declining categories** (bars by `MoM Growth %`).
- **Brand MoM** & **Brand YoY** (bars).
- **Brand sections** (bookmarks or a Brand slicer set to each):
  Mamaearth · The Derma Co. · Aqualogica · Dr. Sheth's · BBlunt · Emerging Brands.
  Each section: sub-category trend (FW/Shampoo/Sun Care), hero-SKU callout,
  Qty vs Value (ASP) decomposition table.

---

## Page 7 — SKU / Article Performance
**Slicers:** Month, Brand, Category, Sub-category, Chain, Pack Size.
**Drill:** use the **Product** hierarchy (Category → Sub-category → Brand →
Article, `DataModel.md` § Hierarchies) on the treemap/contribution visuals for
native drill-down/up; use the **Product (pack)** hierarchy (Category → Brand →
Pack Size → Article) on the pack-size performance bar.

**Visuals:**
- **Top 20 articles by NSV** (bar, Top N=20).
- **Top growing / declining articles** (bars by `MoM Growth %`).
- **Article contribution %** (treemap).
- **Pack-size performance** (bar): `Pack Size` × `NSV`, `MoM Growth %`.
- **Article MoM / YoY movement** (bars).
- **Article TDP** (bar): `Article` × `TDP`.
- **Sales per TDP** (bar): `Article` × `Sales per TDP`.

**Table:** `Article Code`, `Article Description`, `EAN Code`, `Brand`,
`Category`, `Sub-category`, `Pack Size`, `Latest Month NSV`, `Total Offtake Qty`,
`Previous Month NSV`, `MoM Growth %`, `YoY Growth %`, `Contribution %`, `TDP`,
`Sales per TDP`, `TDP Opportunity Quadrant`.

---

## Page 8 — Zone & State Performance
**Slicers:** Month, Brand, Category, Chain.
**Zone order (enforce sort):** East · North · South-1 · South-2 · West · Pan India.
**Drill:** put the **Geography** hierarchy (Zone → State → Chain → Store,
`DataModel.md` § Hierarchies) on the Zone NSV bar and the filled map to enable
native drill-down/up (Zone → State → Chain → Store) instead of the bare `Zone`
field.

**Visuals:**
- **Zone NSV** (bar, sorted by Zone Sort Order) + `Contribution %`.
- **Zone growth %** (bar): `Zone` × `MoM Growth %` (and `YoY Growth %`).
- **State NSV** (bar / filled map): `State` × `NSV`.
- **State contribution** (treemap).
- **Chain performance by zone** (matrix: rows `Zone`, cols `Chain`, value `NSV`).
- **Brand performance by zone** (matrix).
- **Category performance by zone** (matrix).

---

## Page 9 — Nielsen Market Share MoM
**Slicers:** Month, Nielsen Category, Zone.

**Visuals:**
- **Market Share trend by month** (line): Axis `Month`, value `Market Share %`,
  Legend `Nielsen Category`.
- **Market Share by Category** (bar): `Nielsen Category` × `Market Share %`.
- **Market Share by Brand** (bar): `Brand` (competitors) × `Market Share %`,
  highlight Honasa brands.
- **Market Share by Zone** (bar): `Zone` × `Market Share %`.
- **Market Share vs Offtake Growth** (scatter): x `Our Brand Growth %`,
  y `MoM Growth %` (offtake), per Category.
- **TDP vs Market Share** (scatter): x `TDP`, y `Market Share %`.
- **Competitor comparison** (bar): top brands by `Market Share %` with `YoY` bps.

**Table:** `Month`, `Nielsen Category`, `Brand`, `Market Value Sales`,
`Our Brand Sales`, `Market Share %`, `Market Share Volume %`,
`Prev Month Market Share %`, `Market Share MoM Change`, `Market Share BPS Change`,
`Last Year Market Share %`, `Market Share YoY BPS`, `TDP`, `Sales per TDP`.

**Important categories:** Facewash, Shampoo, Sunscreen, Face Serum (others as data allows).

**Data now in the kit (Aug-26 update):** `SeedData/Nielsen/Nielsen_Monthly/nielsen_urban_mt_aug26.csv` (copy into `RawDataFolders/Nielsen_Monthly/` to load it)
holds real Facewash and Shampoo history for market IN URB MT (Aug 23 to Aug 26); set the Zone slicer
to `IN URB MT`. Facewash and Shampoo are both Aug 26, so Month selects the same period for both.

**Added visuals on this page (Chains & Packs block):**
- **Chain contribution** (bar): `Chain Master[Chain]` x `Chain Contribution To Growth pp`; table with
  `Total MT NSV`, `Chain Share of NSV %`, `Chain Growth %`, `Chain Share of Growth %`. Top 6 chains by `Total MT NSV`.
  Internal Offtake (Reliance Brand Counter excluded); read as direction next to the Nielsen share gain.
- **Pack presence** (table): `Fact Nielsen Pack[Pack Size ml]` x `Pack Category Mix %`, `Pack Our Share In Pack %`,
  `Pack Presence Status`, `Pack Gap Amount`; conditional colour on `Pack Presence Status`
  (Not present red, Under-indexed amber, Present green). One table per `Nielsen Category`, value basis (Rs Cr); add `Pack Price Per Ml`, `Pack Volume Share %`,
  `Pack Our Contribution %`. KPI cards: `Packs Not Present`, `Pack Gap Amount`.
- **State x chain exposure** (table): `Nielsen Deck State Exposure` (typed from the review deck, Jun'26, not a workbook cut).

**Nielsen brand cuts (Nielsen Cuts tab of the report; `DAX/18_Nielsen_Brand_Cut_Measures.dax`, table `Fact Nielsen Brand Cut`):** slicers Nielsen Category, Month; filter `Is Category Row` = No on brand visuals.
- **Brand cut table:** `Brand` x `Cut Value Share %`, `Cut Value Less Volume Share pp`, `Cut Brand Price Per Ml`, `Cut Price Index`, `Cut Price Per Ml YoY %`, `Cut WD %`, `Cut WD Change pp`, `Cut ND %`, `Cut Stores`, `Cut Sales Per Store Rs`, `Cut Share Per WD Point`, `Cut SAH %`; Top N 10 on `Cut Value Share %`.
- **Scatter:** x `Cut WD %`, y `Cut Value Share %`, bubble `Cut Brand Value Cr` (who earns more share per distribution point).
- **KPI cards (Mamaearth):** `Cut Price Index`, `Cut WD Less ND pp`, `Cut Share At 95 WD %`, `Cut Share Headroom pp`, `Cut Value Of One Share Point Cr`.

**Account share block (Aug-26 update; Lulu, More Retail, Wellness Forever, Reliance Retail, Reliance Brand Counter):** measures in `DAX/17_Account_Share_Measures.dax`, tables `Fact Account Category`, `Fact Account Category Geo`, `Fact Account Assortment`.
- **Chain share MoM** (line): `Date Table[MonthStart]` x `Account Share %` per `Chain`; More Retail only from Jun 26 (see `Account Scope Note`).
- **Account vs our sales** (clustered column): `Account Sales Lakh` and `Our Account Sales Lakh` by month, with `Account MoM %`.
- **White space / low assortment** (table): `Account Category` x `Category % Of Chain`, `Account Share %`, `Our Articles`, `White Space Flag`, `Share Gap Lakh`.
- **Top 5 categories by Zone and State** (bar, one per Chain): `Fact Account Category Geo[Zone/State]` x `Account Sales Lakh`, Top N 5 on `Account Sales Lakh`. Lulu, More and Reliance; Wellness has no state cut. Only categories with `Relevant For Us` = Yes are flagged.
- **Facewash plan**: card `Face Wash Account Share %` per chain next to Nielsen `Market Share %`; plan levers are in the Nielsen dashboard tab.

**Price & Volume block (same page or a page 9b):** measures in `DAX/16_PriceVolume_Measures.dax`.
- **Market growth split** (table, Nielsen): `Nielsen Category` x Brand with `Nielsen Volume Effect YoY`, `Nielsen Price Mix Effect YoY`,
  `Nielsen Price Per Ml`. Needs `Volume 000 L` and `Price Per Ml` in the Nielsen drop file (present in `nielsen_urban_mt_aug26.csv`).
- **Our MT price / volume** (table by Month): `MT Offtake Qty`, `Total MT NSV`, `MT ASP`, `MT Realisation %`, `MT Volume Effect MoM`, `MT Price Mix Effect MoM`;
  check card `MT Price Volume Check MoM` must be 0.
- **Realisation ladder** (bar): `Chain Master[Chain]` x `MT Realisation %`, sorted high to low, with `Chain Price Index`.
- **Zone price index** (table): `Zone` x `MT ASP`, `Zone Price Index`, `MT Realisation %`.
- **Category presence** (matrix, chain x `Sub-category`): `Subcat Share In Chain %`, `Subcat Share All Chains %`, `Subcat Presence Status`, `Subcat Gap NSV`.
  Nielsen sizes only Facewash and Shampoo; other categories need a Nielsen export in `Nielsen_Monthly` before their market size shows.

**Visit cities and pack-wise brands (added):**
- **Visit cities** (table): `Visit City List[Region]`, `[City]` x `Visit Stores`, `Visit City NSV`, `Visit City NSV MoM %`, `Near Listed NSV`. Slicer on `Store City Master[Visit Status]`
  (Considered / Near listed city / Not considered / City not available). Navi Mumbai, Thane, Mohali, Panchkula, Ernakulam and Howrah are Near listed city,
  with `Store City Master[Nearest Listed City]` showing where they roll up. Card: `Visit Master Match %`.
- **Pack-wise brands** (matrix): rows `Fact Nielsen Pack Brand[Pack Size ml]`, columns `Brand`, value `Brand Share In Pack %`; Mamaearth highlighted, blank = not sold.


---

## Page 10 — TDP Distribution Analysis
**Slicers:** Month, Brand, Category, Sub-category, Chain, Zone, State, Pack Size.
> TDP = Σ ACV % across SKUs. Available at Brand/Category/Sub-cat/Chain/Zone/State/Article/Pack.
**Drill:** put the **Product** hierarchy on the Brand/Article/Category-wise TDP
bars and the **Geography** hierarchy on the Chain-wise TDP bar
(`DataModel.md` § Hierarchies) for native drill-down/up.

**KPI cards:** `TDP`, `ACV %`, `AIC`, `Numeric Distribution`,
`Weighted Distribution`, `Sales per TDP`, `Offtake per TDP`, `TDP MoM Growth %`,
`TDP YoY Growth %`, `TDP Contribution %`.

**Visuals:**
- **Brand-wise TDP / Article-wise TDP / Category-wise TDP / Chain-wise TDP** (bars).
- **TDP vs Sales** (scatter): x `TDP`, y `NSV`, play axis `Month`.
- **TDP vs Market Share** (scatter): x `TDP`, y `Market Share %`.
- **Sales per TDP ranking** (bar).
- **Low TDP / High velocity** (table filtered to quadrant
  `Low TDP / High Velocity — EXPAND`).
- **High TDP / Low velocity** (table filtered to
  `High TDP / Low Velocity — FIX PRODUCTIVITY`).
- **Growth driver** (bar/table): `Growth Driver`, `Sales Growth vs TDP Growth`.

Answers the leadership question — distribution-led vs velocity-led — via
`Growth Driver` and `TDP Opportunity Quadrant`.

---

## Page 11 — Raw Data Export View
**Slicers:** Month, Chain, Zone, State, Brand, Category, Sub-category, Article, Data Source.

**Single wide table** (export-friendly; turn OFF totals, enable word-wrap off):
`Month`, `Chain`, `Account`, `Zone`, `State`, `City`, `Store Code`,
`Store Name`, `Brand`, `Category`, `Sub-category`, `Range`, `Pack Size`,
`Article Code`, `Article Description`, `EAN Code`, `Total Primary NSV`,
`Total Primary Qty`, `Total Offtake NSV`, `Total Offtake Qty`, `Total MRP Sales`,
`Trade Spend`, `Visibility Spend`, `Scheme Spend`, `Contribution Margin`, `CM %`,
`Market Share %`, `TDP`, `ACV %`, `AIC`, `Contribution %`, `MoM Growth %`,
`YoY Growth %`.

Export: visual *…* ▸ Export data ▸ Summarized or Underlying. Permissions per
`RefreshGuide.md` §5.

---

## Page 12 — Data Quality Check
**Visual: matrix/table** with three columns — Error Type · Impacted Rows · Action.
Build a small disconnected `DQ Checks` table (Enter Data) listing each check name
+ its action text, then put the matching measure beside it. Measures
(`06_DataQuality_Measures.dax`):

Missing Month, Missing Chain, Missing Zone, Missing State, Missing Brand,
Missing Category, Missing Article Code, Missing EAN, Duplicate Store Count,
Duplicate Article Count, Blank NSV Values, Negative Sales Values, Unmapped Chain,
Unmapped Brand, Unmapped Category, Unmapped Zone, Missing TDP,
Missing Market Share, Missing PnL Assumptions, Allocation Health Check
(distributor Cont% not summing to 100% in a month → fix the ship-to file or
add a Primary Allocation Override row).

Top cards: `Data Health %` (KPI, green ≥99%), `Total DQ Issues`.
Conditional format Impacted Rows: 0 → green, >0 → red.

**Suggested `DQ Checks` helper rows (Error Type | Action):**
- Missing Chain | Add chain to ChainMaster.csv & refresh
- Unmapped Brand | Add brand to BrandMaster.csv
- Negative Sales | Fix source row / credit note
- Missing EAN | Update ArticleMaster.csv
- Missing TDP | Add SKU to TDP_Monthly file
- Missing PnL Assumptions | Add an approved ALL/ALL/ALL row to AssumptionTable.csv for the missing month(s) — `scripts/check_assumption_coverage.py` (Assumption Coverage Gate, F21) blocks the build until this is done; do not estimate or carry forward a prior month's figures

---

## Page 18 — Refresh Guide (in-report)
A text page reproducing `RefreshGuide.md`: where to paste files, format,
do-not-rename columns, post-refresh checks, and how to export. Use text boxes +
the same theme. (Pages 13–17 in the leadership deck are field-execution images —
optional to recreate; not data pages.)

---

### Field parameters to create (for level toggles)
- **Forecast Level** = { Chain, Zone, Brand, Category } → drives Page 5.
- **TDP Level** = { Brand, Category, Sub-category, Chain, Article, Pack Size } → drives Page 10 axis.
Built into `model.bim`; steps, held-back levels and checks are in `FieldParameters.md`.
Use Modeling ▸ New parameter ▸ Fields if you build it in Desktop.
