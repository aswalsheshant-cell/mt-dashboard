// =====================================================================
// QUERY: Exception Rules
// Source: SeedData\Masters\Exception_Rules.csv  (repo-relative to pRootFolder)
// Role: the list of exception rules (rule, metric, measure, owner, action, due, status). The numbers that decide
// a breach are NOT here: they come from 'Dim RAG Threshold' (PowerQuery/64). This table says who owns a rule and
// what to do; DAX/27_Exception_Measures.dax says whether it is breached right now.
// Owner, Action and Due Days are filled in by the business. "TBD (human)" means nobody has been named yet.
// Status: READY = threshold and measure exist and the rule is counted; anything else is listed but not counted.
// Kept DISCONNECTED (no modelled relationship).
// =====================================================================
let
    Source = Csv.Document(
        File.Contents(pRootFolder & "\SeedData\Masters\Exception_Rules.csv"),
        [Delimiter=",", Columns=10, Encoding=65001, QuoteStyle=QuoteStyle.Csv]
    ),
    Promoted = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Typed = Table.TransformColumnTypes(Promoted, {
        {"Rule ID", type text},
        {"Rule Name", type text},
        {"Metric Key", type text},
        {"Measure", type text},
        {"Trigger", type text},
        {"Owner", type text},
        {"Action", type text},
        {"Due Days", Int64.Type},
        {"Status", type text},
        {"Note", type text}
    }, "en-US")
in
    Typed
