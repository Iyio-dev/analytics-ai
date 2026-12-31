# Proposed delivery sequence

Allow 6–8 part-time weeks for a focused pilot after discovery. Re-estimate after testing real files. Reduce scope before relaxing verification.

| Phase | Deliverable | Acceptance example |
| --- | --- | --- |
| 0 • Discovery | Interviews, sample files, manual checks and scope choice | Record decision under the [field guide](discovery.md) |
| 1 • Foundation | React shell, FastAPI health endpoint, CSV import and preview, preview deployment | Valid UTF-8 CSV preserves identifiers. Malformed and oversized files get useful errors |
| 2 • Profile | TSV, XLSX sheet selection, Forms and Kobo exports, missingness, types, distinct counts and ranges | Keep summary sheet separate, report all rows and distinguish blanks from zeros |
| 3 • Clean | Preview, apply, undo, log, CSV and Excel export | Reverse a duplicate exclusion and reconcile counts across views |
| 4 • Dashboard | KPIs, filters, accessible tables, charts and downloads | Reproduce both benchmarks and validate filtered denominators |
| 5 • AI | Structured questions, summaries, quotas and fallback | Reject invented fields and mismatched figures. Complete analysis with provider offline |
| 6 • Reporting | PDF, editable Word, Likert distributions and cross-tabs | Match dashboard totals, cite methods and show missing answers. Add statistical tests only after review |
| 7 • Beta | Device and concurrency tests, feedback, cost and retention measurements | Review 20-person results. Check isolation, expiry and restart recovery before public use |

Engineering owns implementation, deployment and performance. The analyst owns definitions, independent reconciliation, test suitability and research sessions. Jointly sign off outputs. Use the smallest useful slice when a milestone is too large.
