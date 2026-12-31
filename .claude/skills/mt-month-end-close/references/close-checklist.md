# Month-end close checklist

WD = working day of the following month. Owners and due days are a starting proposal.
Change them to match the real team.

| # | Step | Evidence of done | Owner role | Due |
|---|---|---|---|---|
| 1 | Offtake files received (`PowerBI/RawDataFolders/Offtake_Monthly/`) | Every expected chain present | MT analyst | WD3 |
| 2 | Primary files received (`Primary_Article_Monthly/`, `Primary_ShipTo_Monthly/`) | Month present, total matches SAP | MT analyst | WD3 |
| 3 | Distributor secondary / DMS received (`SecondarySales_Monthly/`) | Every distributor present or listed as missing | Sales ops | WD4 |
| 4 | Claims and DN register received | Total matches the register's own grand total | Finance | WD5 |
| 5 | Targets and master changes (new, closed, renamed stores) confirmed | Change list, or "none" | MT analyst | WD4 |
| 6 | Visibility, POSM and planogram compliance received | Stores reported out of stores planned | Field / VM | WD5 |
| 7 | Data loaded | `build_dashboard_data.py` partial mode finished without error | MT analyst | WD5 |
| 8 | Totals tie to source | `python scripts/mt_channel_reconciliation.py` exits 0 | MT analyst | WD5 |
| 9 | Release checks | `python scripts/ci_validate_datajs.py` passes; earlier years unchanged | MT analyst | WD6 |
| 10 | Dashboard checked | Serve `dashboard/` on port 8899, run `node tests/dashboard_sweep.js`, no errors | MT analyst | WD6 |
| 11 | QBR or monthly pack numbers match the dashboard | Each figure traced | MT analyst | WD7 |
| 12 | Sign-off and publish | User approval recorded | MT lead | WD7 |

A hold on steps 1, 2 or 8 holds the whole close. Other pending steps can go out as a
listed exception.

The repository root file MONTHLY_REFRESH_PROCEDURE.md has the detailed offtake commands for step 7.
