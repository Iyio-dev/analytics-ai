# Proposed features and delivery plan

**Current scope** — Document the discussion in the four context files only. Phase 0 covers feasibility, requirements, research planning and the choice of a first workflow. Implementation remains proposed.

## Proposed delivery sequence

Allow 6–8 part-time weeks for a focused pilot after discovery. Re-estimate after testing real files. Reduce scope before relaxing verification.

| Phase | Deliverable | Acceptance example |
| --- | --- | --- |
| 0 • Discovery | Interviews, sample files, manual checks and scope choice | Record decision under the [discovery plan](work-recap.md) |
| 1 • Foundation | React shell, FastAPI health endpoint, CSV import and preview, preview deployment | Valid UTF-8 CSV preserves identifiers. Malformed and oversized files get useful errors |
| 2 • Profile | TSV, XLSX sheet selection, Forms and Kobo exports, missingness, types, distinct counts and ranges | Keep summary sheet separate, report all rows and distinguish blanks from zeros |
| 3 • Clean | Preview, apply, undo, log, CSV and Excel export | Reverse a duplicate exclusion and reconcile counts across views |
| 4 • Dashboard | KPIs, filters, accessible tables, charts and downloads | Reproduce both benchmarks and validate filtered denominators |
| 5 • AI | Structured questions, summaries, quotas and fallback | Reject invented fields and mismatched figures. Complete analysis with provider offline |
| 6 • Reporting | PDF, editable Word, Likert distributions and cross-tabs | Match dashboard totals, cite methods and show missing answers. Add statistical tests only after review |
| 7 • Beta | Device and concurrency tests, feedback, cost and retention measurements | Review 20-person results. Check isolation, expiry and restart recovery before public use |

Engineering owns implementation, deployment and performance. The analyst owns definitions, independent reconciliation, test suitability and research sessions. Jointly sign off outputs. Use the smallest useful slice when a milestone is too large.

## Proposed release boundaries

- First usable version. Prioritize small CSV files, clear data quality findings, reversible cleaning, basic descriptive statistics, charts and downloadable results. Add XLSX and TSV using the same review process.
- Reports. Support CSV and Excel for data, PNG for charts, PDF for sharing and Word for editing. AI can draft explanations from verified metrics. A deterministic template must remain available.
- Research tools. Check Likert direction and response bases. Add cross-tabs, chi-square, t-tests, ANOVA, confidence intervals, regression and reliability analysis only with appropriate checks.
- Reliability. Handle cold starts, unreadable files, interrupted sessions, invalid questions, AI outages and memory limits. Explain how a user can recover without losing the original file.

## Beyond the pilot

Consider JSON, Parquet, SPSS, Stata, Sheets, database/API connections and eventually PDF extraction. Prioritize by observed file frequency. Evaluate regression, reliability, forecasting and scikit-learn only where assumptions and validation are clear. Defer mobile apps, live collaboration, payments and agents. Possible exports include PNG, PowerPoint and a notebook with README and methodology. GitHub publication must be explicit, with private data excluded by default.

## Commercial options to test

Keep core cleaning and visualizations free. Experiment with advanced report exports, higher quotas and saved work only after users demonstrate recurring value. See [market and cost assumptions](notes.md).
