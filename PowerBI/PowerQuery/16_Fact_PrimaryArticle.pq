// =====================================================================
// QUERY: Fact Primary Article  (File 2 — article-wise primary, DIST-allocated)
// Source: RawDataFolders\Primary_Article_Monthly\
//   (month-wise CSVs from the article-wise primary .xlsb, produced by
//    scripts/split_primary_article_xlsb.py — pass --header-row 1: the current
//    business format has a reference/annotation row ABOVE the real header)
// Grain: Month x Customer(Ship-to) x Chain x Brand x Article — after the
//   DIST allocation below, one source Dist. row becomes one row PER CHAIN.
//
// MAPPING LOCKED to the CURRENT business headers (per the maintained file --
// do not assume old names):
//   FY, Month, Channel, Inv. Date, Cust-SAP Code, Ship To Name, EAN No.,
//   net_content, brand, PPT Category, category, sub_category, range,
//   Description, MRP (article MRP), Inv Qty, Inv. Net value(LOC),
//   Inv. Tax Amount(LOC), Total MRP sales, Avg Tot, MTD-Sale type, PO Type,
//   "Chain name for Dashboard" (one header cell containing a line break --
//   normalised to a single space below), Zone, State
//
// DIST ALLOCATION (mirrors allocate_dist_primary() in
// scripts/build_dashboard_data.py exactly):
//   * PO Type = 'Dist.' rows have a BLANK "Chain name for Dashboard" -- they
//     are exploded across chains by 'Dist Cont Weights' (query 41), joined on
//     Ship To Name x Brand x Month. Inv Qty / Total MRP sales / NSV / Tax are
//     scaled by the normalised cont% (sums to exactly 1 per key, so totals
//     reconcile to the input by construction). Article MRP is per-unit and is
//     NOT scaled. Avg Tot is a ratio, invariant under the split.
//   * Direct rows keep their own "Chain name for Dashboard".
//   * Dist. rows with no cont-sheet entry get Chain = "Unmapped Chain" --
//     never blank, never the distributor's Ship To Name.
//   * Ship To Name stays a CUSTOMER/distributor field; the dashboard chain
//     field is always [Chain].
// NOTE the flag lives in **PO Type** (Direct / Dist.), NOT in MTD-Sale type
// (which holds Sales / MRN / Cancel Invoice / FOC).
// =====================================================================
let
    Source = fnCombineFolder(pRootFolder & "\RawDataFolders\Primary_Article_Monthly"),

    // normalise headers: collapse the embedded line break in
    // "Chain name(lf)for Dashboard" and squeeze doubled spaces
    FixedNames = Table.TransformColumnNames(Source, each
        Text.Trim(Text.Replace(Text.Replace(Text.Replace(_, "#(lf)", " "), "#(cr)", " "), "  ", " "))),

    // Apr'25-May'26 files call these columns "Chain name" and "MRP Rate"; Jun'26+
    // files use "Chain name for Dashboard" and "MRP". Same meaning (checked:
    // Qty x MRP = Total MRP sales on both). Without this, MissingField.UseNull
    // left Chain Dash and Article MRP blank for 14 months.
    fnAlias = (t as table, newName as text, oldName as text) as table =>
        if not Table.HasColumns(t, oldName) then t
        else if not Table.HasColumns(t, newName) then Table.RenameColumns(t, {{oldName, newName}})
        else Table.RenameColumns(
            Table.RemoveColumns(
                Table.AddColumn(t, "__merged", each Record.Field(_, newName) ?? Record.Field(_, oldName)),
                {newName, oldName}),
            {{"__merged", newName}}),
    AliasChain = fnAlias(FixedNames, "Chain name for Dashboard", "Chain name"),
    AliasNames = fnAlias(AliasChain, "MRP", "MRP Rate"),

    Picked = Table.SelectColumns(AliasNames, {
        "FY", "Month", "Channel", "Inv. Date", "Cust-SAP Code", "Ship To Name",
        "EAN No.", "net_content", "brand", "PPT Category",
        "category", "sub_category", "range", "Description", "MRP",
        "Inv Qty", "Inv. Net value(LOC)", "Inv. Tax Amount(LOC)", "Total MRP sales", "Avg Tot",
        "MTD-Sale type", "PO Type", "Chain name for Dashboard", "Zone", "State"
    }, MissingField.UseNull),

    Renamed = Table.RenameColumns(Picked, {
        {"FY", "FY Year"},
        {"Cust-SAP Code", "Customer Code"},
        {"EAN No.", "EAN Code"},
        {"Description", "Article Description"},
        {"brand", "Brand"},
        {"PPT Category", "PPT Category"},
        {"category", "Category"},
        {"sub_category", "Sub-category"},
        {"range", "Range"},
        {"MRP", "Article MRP"},
        {"Inv Qty", "Primary Qty"},
        {"Inv. Net value(LOC)", "Primary NSV"},
        {"Inv. Tax Amount(LOC)", "Primary Tax Amount"},
        {"Total MRP sales", "Primary MRP"},
        {"Avg Tot", "Avg TOT"},
        {"Chain name for Dashboard", "Chain Dash"}
    }),

    Typed = Table.TransformColumnTypes(Renamed, {
        {"FY Year", type text}, {"Month", type text}, {"Channel", type text},
        {"Customer Code", type text}, {"Ship To Name", type text},
        {"EAN Code", type text}, {"net_content", type text}, {"Brand", type text},
        {"PPT Category", type text}, {"Category", type text}, {"Sub-category", type text},
        {"Range", type text}, {"Article Description", type text},
        {"Article MRP", type number}, {"Primary Qty", type number},
        {"Primary NSV", type number}, {"Primary Tax Amount", type number},
        {"Primary MRP", type number}, {"Avg TOT", type number},
        {"MTD-Sale type", type text}, {"PO Type", type text},
        {"Chain Dash", type text}, {"Zone", type text}, {"State", type text}
    }),

    // Channel scope (parameter pPrimaryChannel). Spelling is folded first because the
    // files hold both "EB2B" and "Eb2b". "MT" drops EB2B and SIS rows only; every MT chain,
    // Reliance included, stays. "ALL" keeps everything.
    ChannelNorm = Table.TransformColumns(Typed, {{"Channel", each Text.Upper(Text.Trim(Text.From(_ ?? ""))), type text}}),
    ChannelScoped = if Text.Upper(pPrimaryChannel) = "ALL" then ChannelNorm
        else Table.SelectRows(ChannelNorm, each [Channel] = Text.Upper(Text.Trim(pPrimaryChannel))),

    // MonthStart from "April'24"/"Apr'24" text, a date value, or an Excel serial
    AddMonthStart = Table.AddColumn(ChannelScoped, "MonthStart", each
        let v = [Month]
        in  if v = null then null
            else if Value.Is(v, type date) then Date.StartOfMonth(v)
            else if Value.Is(v, type number) then Date.StartOfMonth(Date.From(v))
            else
                let m = Text.Start(Text.BeforeDelimiter(Text.From(v), "'"), 3),
                    yy = Text.AfterDelimiter(Text.From(v), "'"),
                    mn = Record.FieldOrDefault([Jan=1,Feb=2,Mar=3,Apr=4,May=5,Jun=6,Jul=7,Aug=8,Sep=9,Oct=10,Nov=11,Dec=12], m, null)
                in if mn = null or yy = "" then null else #date(2000 + Number.FromText(yy), mn, 1),
        type date),

    Cleaned = Table.SelectRows(AddMonthStart, each [Primary NSV] <> null or [Primary Qty] <> null),

    // ---------- DIST -> Chain allocation ----------
    AddIsDist = Table.AddColumn(Cleaned, "Is Dist", each
        Text.Lower(Text.Trim(Text.From([PO Type] ?? ""))) = "dist."
        or Text.Lower(Text.Trim(Text.From([PO Type] ?? ""))) = "dist", type logical),

    DirectRows = Table.SelectRows(AddIsDist, each not [Is Dist]),
    DirectFinal = Table.AddColumn(DirectRows, "Chain", each [Chain Dash], type text),

    DistRows = Table.SelectRows(AddIsDist, each [Is Dist]),
    DistKeys1 = Table.AddColumn(DistRows, "ShipTo Key", each Text.Lower(Text.Trim([Ship To Name] ?? "")), type text),
    DistKeys2 = Table.AddColumn(DistKeys1, "Brand Key", each Text.Lower(Text.Trim([Brand] ?? "")), type text),
    Merged = Table.NestedJoin(DistKeys2, {"ShipTo Key", "Brand Key", "MonthStart"},
        #"Dist Cont Weights", {"ShipTo Key", "Brand Key", "MonthStart"},
        "W", JoinKind.LeftOuter),
    ExpandedW = Table.ExpandTableColumn(Merged, "W",
        {"Chain Name", "Frac", "Source Type", "Approval Status", "Provisional Flag"}),
    // scale measures by cont% (unmatched rows keep Frac=1 and go to "Unmapped Chain")
    FillFrac      = Table.ReplaceValue(ExpandedW, null, 1,       Replacer.ReplaceValue, {"Frac"}),
    FillSrcType   = Table.ReplaceValue(FillFrac,  null, "Unmapped (no ShipTo data)",
                        Replacer.ReplaceValue, {"Source Type"}),
    FillApproval  = Table.ReplaceValue(FillSrcType, null, "Unmapped",
                        Replacer.ReplaceValue, {"Approval Status"}),
    FillProv      = Table.ReplaceValue(FillApproval, null, false, Replacer.ReplaceValue, {"Provisional Flag"}),
    Alloc1 = Table.AddColumn(FillProv, "Primary Qty Alloc", each ([Primary Qty] ?? 0) * [Frac], type number),
    Alloc2 = Table.AddColumn(Alloc1, "Primary NSV Alloc", each ([Primary NSV] ?? 0) * [Frac], type number),
    Alloc3 = Table.AddColumn(Alloc2, "Primary MRP Alloc", each ([Primary MRP] ?? 0) * [Frac], type number),
    Alloc4 = Table.AddColumn(Alloc3, "Primary Tax Alloc", each
        if [Primary Tax Amount] = null then null else [Primary Tax Amount] * [Frac], type number),
    DistChain = Table.AddColumn(Alloc4, "Chain", each
        if [Chain Name] <> null then [Chain Name] else "Unmapped Chain", type text),
    // Allocation Status: readable label for the QC page and DAX measures
    DistAllocStatus = Table.AddColumn(DistChain, "Allocation Status", each
        if [Chain Name] = null        then "Unmapped"
        else if [Provisional Flag]    then "Provisional"
        else "Allocated", type text),
    DistSwap = Table.RemoveColumns(
        Table.RenameColumns(
            Table.RemoveColumns(DistAllocStatus, {"Primary Qty", "Primary NSV", "Primary MRP", "Primary Tax Amount"}),
            {{"Primary Qty Alloc", "Primary Qty"}, {"Primary NSV Alloc", "Primary NSV"},
             {"Primary MRP Alloc", "Primary MRP"}, {"Primary Tax Alloc", "Primary Tax Amount"}}),
        {"ShipTo Key", "Brand Key", "Chain Name", "Frac", "Approval Status"}),

    // Add matching governance columns to Direct rows (no allocation applied)
    DirectWithGov = Table.AddColumn(
        Table.AddColumn(
          Table.AddColumn(DirectFinal,
            "Source Type", each null, type text),
          "Provisional Flag", each false, type logical),
        "Allocation Status", each "Direct", type text),

    // "Is Dist" stays: [Dist Allocation Coverage %] in DAX/07 filters on it.
    Combined = Table.Combine({DirectWithGov, DistSwap}),

    // article key: EAN -> cleaned Description (the current format has no Article Code)
    AddKey = Table.AddColumn(Combined, "Article Key", each
        if [EAN Code] <> null and Text.Trim([EAN Code]) <> "" then "EAN:" & [EAN Code]
        else "DESC:" & Text.Upper(Text.Trim(Text.From([Article Description]))), type text),

    // brand spelling normalisation (keep in sync with Brand Master)
    FixBrand = Table.ReplaceValue(AddKey, "BBLUNT", "BBlunt", Replacer.ReplaceText, {"Brand"}),

    // one name per chain -- owner-confirmed 2026-10-11, same as CHAIN_ALIASES in
    // scripts/build_dashboard_data.py: Hypermax City / CARREFOUR = Carrefour, Octopolis = Apna Klub,
    // Dabur New U = H&B. Applied to Direct AND Dist-allocated rows (the override file uses "Dabur New U").
    FixChain1 = Table.ReplaceValue(FixBrand,  "Hypermax City Private Limited", "Carrefour", Replacer.ReplaceValue, {"Chain"}),
    FixChain2 = Table.ReplaceValue(FixChain1, "CARREFOUR",                      "Carrefour", Replacer.ReplaceValue, {"Chain"}),
    FixChain3 = Table.ReplaceValue(FixChain2, "Octopolis Technologies Pvt Ltd", "Apna Klub", Replacer.ReplaceValue, {"Chain"}),
    FixChain4 = Table.ReplaceValue(FixChain3, "Dabur New U",                    "H&B",       Replacer.ReplaceValue, {"Chain"}),
    // Owner 2026-10-18: "Dabur New" (as written in the Sep'26 Cont% split table) is the same chain as H&B
    FixChain4b = Table.ReplaceValue(FixChain4, "Dabur New",                     "H&B",       Replacer.ReplaceValue, {"Chain"}),
    FixChain5 = Table.ReplaceValue(FixChain4b, "Centro",                        "Azorte",    Replacer.ReplaceValue, {"Chain"}),
    // FY Year is DERIVED from the month (MonthStart) with fnFYLabel (THE ONE FY RULE) -- never
    // copied from the source file -- so it always matches 'Date Table'[FY Year] and FY28+
    // appears on its own. Falls back to the source text only when the month itself is missing.
    FYNew = Table.AddColumn(FixChain5, "FY Year New",
        each if [MonthStart] = null then [FY Year] else fnFYLabel([MonthStart]), type text),
    FYDropOld = Table.RemoveColumns(FYNew, {"FY Year"}),
    FYDerived = Table.RenameColumns(FYDropOld, {{"FY Year New", "FY Year"}})
in
    FYDerived
