# Where we stopped

**31 December 2026 • Planning complete for the proposed sequence. Phase 1 setup is next.** The project discussion is consolidated into the four context files. The repository is documentation-only. No application, deployment, paid service or user research has been completed.

The initial research covered competing tools, costs, architecture and the MVP sequence. Earlier exploratory work included a synthetic walkthrough and reference checks. Those artifacts are in Git history only. Three Python tests and script-level checks passed on the samples. Visual browser testing was not completed. These results establish example answers only.

The next discovery decision is whether questionnaire analysis should be the first workflow. No participants have been interviewed and no outreach has been sent.

## Phase 1 readiness

The [full setup checklist](proposed-features.md#phase-1-setup) separates account access, development tools, settings and deployment. Prior discovery work continues in parallel. It no longer has a separate phase number.

- [x] Existing GitHub repository and four planning files verified.
- [ ] Confirm Cloudflare Pages and Render access to this repository and check available free capacity.
- [ ] Confirm the developer workspace, runtimes, branch and independent sample answers.
- [ ] Create the frontend and backend, ignore private data and verify a local health request.
- [ ] Deploy the API and website, connect their origins and test both from a fresh browser.
- [ ] Record the verified URLs, release commit, health result and remaining issues. Leave AI off until Phase 8.

No hosting changes, code scaffold or account configuration were requested in this planning update.

## Discovery field guide

### First 3–5 days

1. Analyst independently recalculates both examples in a spreadsheet before consulting the answer key. Engineer checks the Python suite. Resolve any discrepancy.
2. Recruit five people with recent spreadsheet work for discovery. Include undergraduate and postgraduate researchers, a practising analyst and a business or field survey operator. Expand to five per group for a 20-person pilot. Participation is voluntary.
3. Observe the last real task first. Then use a synthetic example and the [screen walkthrough](features.md). Keep contact details separate. Accept only permitted, de-identified samples. Never put them in this repository.
4. Compare recurring problems, existing workarounds, actual time and consequences. Choose one workflow and document contrary evidence.

**Invitation draft**

Could you spare 15 minutes to walk me through the last spreadsheet you had to clean or explain? We are testing an idea for checking figures before making charts. You can use our sample file and keep your own data private.

### Interview script

- What did the last file contain and what decision depended on it? How often does that happen?
- Walk through your tools and the hardest step. How long did it take? Did anyone have to redo it?
- How did you check the answer? What would stop you uploading that file online?
- Using the survey example, find the share of valid respondents who recommend the service. Explain which rows count. For sales, compare the two months without double counting.
- Show the walkthrough. Ask which change they would reject and what evidence they would need to share the report. What output would they use immediately?
- What have you already paid for similar work? Would you bring a second file? Request permission for a follow-up.

Use a private log with these fields. participant_code, segment, last_task, frequency, current_tool, pain, baseline_min, safe_example, tool_min, completed_unaided, exported, verified, return_30d, paid_ngn, objection. Use random participant codes. Leave unobserved fields blank. No names, raw answers or sensitive details in repository history.

### Decisions

Proposed discovery rule: proceed with the first workflow if at least three of five describe the same recent difficulty and two can provide safe examples. Otherwise narrow the segment and repeat. Current evidence is zero interviews. Record the decision, counts, dissenting cases and next experiment.

During beta use comparable tasks and alternate tool order. Time from file selection through verified output. Aim for 15/20 completing unaided, 12/20 exporting, 6/20 returning with another dataset within 30 days and 3/20 actual purchases once payments exist. Record stated interest separately. Calculate median paired time saving as (baseline − tool time) / baseline for positive baselines, disclosing incomplete pairs. Target 50%. Require at least 95% successful supported uploads and 100% agreement on critical benchmark results. Investigate every discrepancy before releasing. Five interviews cannot establish retention or revenue.

### Paper exercise

Use the six synthetic rows below and sketch the proposed screens on paper. Begin with all rows included. Ask the participant to report the recommendation rate after addressing the confirmed repeat. Ask how they treated the blank, why a city might appear more than once and whether they could defend the reported number.

Record whether they can explain both denominators before offering help. Ask them to filter the raw LAGOS category before standardizing. It has no valid answers. Check that they distinguish this from 0%. After standardization, show all cities again. Have them select Ibadan and repeat the calculation, then undo the exclusion. Keep the answer key out of sight.

### Decision record

Current decision is pending interviews. After session five, record only the following aggregate evidence.

| Measure | Result |
| --- | --- |
| Completed sessions | 0 of 5 |
| Most frequent recent difficulty and count | Unobserved |
| People able to provide permitted samples | Unobserved |
| Counterexample or reason to keep current tools | Unobserved |
| Chosen audience and follow-up experiment | Pending |

## Synthetic exercise data

Each row represents one submission. Quotation marks preserve whitespace.

```csv
id,city,recommend
001," Lagos ",Yes
002,Ibadan,Yes
002,Ibadan,Yes
003,LAGOS,
004,Ibadan,No
005,Lagos,Yes
```

For the sales exercise, use four orders dated 10 and 11 January and 12 and 13 February 2026. Their respective amounts are ₦1,500, −₦500, ₦800 and ₦400. The separate summary sheet repeats the monthly totals. Use it only to reconcile the orders.

### Spreadsheet cross-check • 31 December 2026

A separate LibreOffice Calc recalculation agreed on 11 checks. In the synthetic survey, use a running COUNTIF on ID and keep first occurrences only because duplicate 002 was confirmed. Trim and uppercase the city labels. The retained count is 5, with 3 Lagos and 2 Ibadan. COUNTIFS on first occurrences with nonempty answers gives 4. Three Yes answers give 75%, compared with 80% before removal. In Orders use SUMIF against the ISO month prefixes. Totals of ₦1,000 and ₦1,200 match Summary, adding to ₦2,200 with 20% growth. This is a second calculation method. Human review and real participant testing remain open.
