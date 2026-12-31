# Analysis contract and answer key

Use only identified inputs. When given a file alone, begin exploration. Match supplied methodology and report layout without importing example figures. Inspect sheets, headers, row unit, date range, units, missingness, anomalies and possible duplicates. Ask one focused question when ambiguity could change the answer. Never silently resolve ambiguous dates, drop outliers or fill missing values.

Preserve source values. Show per-step affected rows, before and after examples, reasons and reversibility. Reconcile totals and report the base for each rate. Flag incomplete periods, small samples and partial reads. Compare equivalent groups and periods. If the prior total is zero, show absolute change and leave relative growth undefined.

Explore frequencies, mean, median, mode, range, variance, standard deviation, percentiles, skew, correlations and group differences where meaningful. State sample versus population conventions. For multiple selections separate respondent counts from choice counts. Verify scale direction before combining Likert items. Before chi-square, paired or independent t-tests, ANOVA or regression, establish the design, independence, sample adequacy and method assumptions. Report effect sizes, uncertainty and limitations. Do not infer causation from association.

Lead reports with a supported finding. Include scope, objectives, quality, methodology, tables, charts, tests if justified, limitations, one evidence-based next action and a reproducibility appendix. Separate observation from interpretation. State exactly what could not be verified.

## Synthetic reference cases

- Survey: six submissions. For this exercise only, the owner confirms the repeated 002 is accidental. Keep its first occurrence. Trim and normalize city case. Five submissions remain, three in Lagos and two in Ibadan. One skipped the question. Three of four valid answers are Yes (75%). Counting the blank as No would incorrectly give 60%. With no duplicate exclusion the valid rate is 4/5. Avoid generalization from this sample.
- Sales: one row per order on Orders. Summary repeats monthly totals for reconciliation only. Amounts are NGN, refunds negative. January 2026 is 1,500 minus 500. February is 800 plus 400. Net total 2,200. Monthly change 200/1,000 = 20%. Assume both months complete only for this exercise.

Have a reviewer independently reproduce both in a pivot table. Future application tests must compare actual pipeline outputs with these constants. The reference tests alone cannot validate a future app.

## Spreadsheet cross-check • 31 December 2026

A separate LibreOffice Calc recalculation agreed on 11 checks. In the synthetic survey, use a running COUNTIF on ID and keep first occurrences only because duplicate 002 was confirmed. Trim and uppercase the city labels. The retained count is 5, with 3 Lagos and 2 Ibadan. COUNTIFS on first occurrences with nonempty answers gives 4. Three Yes answers give 75%, compared with 80% before removal. In Orders use SUMIF against the ISO month prefixes. Totals of ₦1,000 and ₦1,200 match Summary, adding to ₦2,200 with 20% growth. This is a second calculation method. Human review and real participant testing remain open.
