// =====================================================================
// QUERY: Chain Alias   (Alias -> Chain Master name)
// Raw offtake files spell chains many ways (Dmart, FSN, H&G, Sancus(Rmt) ...).
// Fact Offtake Sales maps its [Chain] through this table so every row lands on
// a name that exists in Chain Master. Edit via scripts/build_chain_alias_csv.py
// (do not hand-edit the CSV). Alias is stored lower-case, trimmed.
// =====================================================================
let
    Source = Csv.Document(File.Contents(pRootFolder & "\SeedData\Masters\ChainAlias.csv"),
        [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    Headers = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Typed = Table.TransformColumnTypes(Headers, {{"Alias", type text}, {"Chain", type text}}),
    Deduped = Table.Distinct(Typed, {"Alias"})
in
    Deduped
