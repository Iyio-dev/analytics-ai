# Analytics AI • Product overview

**Status** — Planning and discovery. Phase 1 is setup and has not started. No application features have shipped. This file describes the intended experience and the standards for evaluating it.

A user opens a website, selects a messy dataset and receives an analysis without installing software or writing a prompt. They review corrections, check the figures behind a chart and export the result. The core workflow must work even when AI services are unavailable.

## Delivery milestones

The [phase plan](proposed-features.md) covers setup and release checks. Phases 1–2 connect the website and API and isolate temporary sessions. Phases 3–5 import, profile and clean data. Phases 6–7 calculate and visualize verified results. Phases 8–9 add optional AI and reports. Phases 10–11 cover launch and user validation. Saved work and advanced tools remain conditional.

## Who it should help

| Audience | Task | Useful output |
| --- | --- | --- |
| Students and researchers | Interpret questionnaire exports from Google Forms, Microsoft Forms or KoboToolbox | Demographics, valid response counts, Likert distributions and editable research tables |
| Analysts | Explore an unfamiliar spreadsheet and document their work | Schema, quality report, transformation history and reproducible findings |
| Small businesses | Compare revenue, products, locations and buying patterns | Reconciled sales trends with refunds and incomplete periods flagged |
| NGOs and programme teams | Check field submissions and compare regions | Beneficiary distributions, response quality and monitoring indicators |

## Core workflow

1. Select a CSV, TSV or XLSX file. Inspect sheets and confirm what each row represents. Show useful errors for unsupported files.
2. Preview quality issues. Distinguish blanks, duplicates, inconsistent labels, mixed units, ambiguous dates, text-formatted numbers and potential outliers.
3. Review suggested corrections separately. Show affected rows and preserve identifiers with leading zeros. Allow undo and export of cleaned data.
4. Explore an interactive dashboard with summary cards, accessible tables, charts, filters and calculation details. Adapt the layout to the dataset.
5. Ask follow-up questions in plain language. Use verified figures to explain patterns, flag uncertainty and suggest a next analysis.
6. Export a report, tables, charts and a record of changes. Keep results consistent across views.

Suggested navigation includes Home, My Projects, Upload Dataset, Data Explorer, Data Cleaning, Analysis, Dashboard, AI Assistant, Reports and Settings. Saved projects and accounts are conditional on pilot demand.

## Analysis contract and answer key

Use only identified inputs. When given a file alone, begin exploration. Match supplied methodology and report layout without importing example figures. Inspect sheets, headers, row unit, date range, units, missingness, anomalies and possible duplicates. Ask one focused question when ambiguity could change the answer. Never silently resolve ambiguous dates, drop outliers or fill missing values.

Preserve source values. Show per-step affected rows, before and after examples, reasons and reversibility. Reconcile totals and report the base for each rate. Flag incomplete periods, small samples and partial reads. Compare equivalent groups and periods. If the prior total is zero, show absolute change and leave relative growth undefined.

Explore frequencies, mean, median, mode, range, variance, standard deviation, percentiles, skew, correlations and group differences where meaningful. State sample versus population conventions. For multiple selections separate respondent counts from choice counts. Verify scale direction before combining Likert items. Before chi-square, paired or independent t-tests, ANOVA or regression, establish the design, independence, sample adequacy and method assumptions. Report effect sizes, uncertainty and limitations. Do not infer causation from association.

Lead reports with a supported finding. Include scope, objectives, quality, methodology, tables, charts, tests if justified, limitations, one evidence-based next action and a reproducibility appendix. Separate observation from interpretation. State exactly what could not be verified.

### Synthetic reference cases

- Survey: six submissions. For this exercise only, the owner confirms the repeated 002 is accidental. Keep its first occurrence. Trim and normalize city case. Five submissions remain, three in Lagos and two in Ibadan. One skipped the question. Three of four valid answers are Yes (75%). Counting the blank as No would incorrectly give 60%. With no duplicate exclusion the valid rate is 4/5. Avoid generalization from this sample.
- Sales: one row per order on Orders. Summary repeats monthly totals for reconciliation only. Amounts are NGN, refunds negative. January 2026 is 1,500 minus 500. February is 800 plus 400. Net total 2,200. Monthly change 200/1,000 = 20%. Assume both months complete only for this exercise.

Have a reviewer independently reproduce both in a pivot table. Future application tests must compare actual pipeline outputs with these constants. The reference tests alone cannot validate a future app.



## Screen walkthrough for interviews

Use these as paper screens. Reveal one step at a time. Ask the participant what they expect next before showing the answer.

| Screen | What the participant sees | Action |
| --- | --- | --- |
| Home | Try a sample • Choose CSV or Excel • Temporary session | Choose survey.csv |
| Explorer | 6 submissions, 3 fields, preview with row numbers | Confirm one row is a submission |
| Review | One repeated row, one blank answer, one category variation | Compare rows, approve changes separately or keep original |
| Dashboard | 3 of 4 answered Yes (75%). One of five retained submissions skipped the question | Inspect calculation or filter by city |
| Report | Finding, counts, exclusions, small-sample warning and next step | Export table or undo the exclusion |
| Assistant | Ask a question • AI unavailable still leaves tables accessible | Ask for a subgroup and inspect supporting counts |

On phones stack the finding, denominator and review button above the chart. On desktop place the cleaning history beside the table. Always offer the table as an alternative to the chart. Use bars for categories, stacked bars for scales, lines for time, histograms for distributions, scatter plots for paired measures, box plots for group spreads and heatmaps for correlation. Avoid implying causation.

Test a rejected change. Keeping the duplicate yields 4 of 5 answered Yes (80%). Check that every dependent view changes. For sales, ask which sheet holds transactions. If the user cannot tell, stop and ask for clarification.
