# Project notes

## Working agreement

Repository [Iyio-dev/analytics-ai](https://github.com/Iyio-dev/analytics-ai) is public. Keep personal information, participant notes, real datasets and credentials outside Git. Analytics AI is a working name.

Read all four context files at the start of each task. Record agreed scope in [proposed features](proposed-features.md), distinguish planned and shipped capabilities in [features](features.md), keep decisions here and record progress in [work recap](work-recap.md). Keep documentation in these four files. Check affected data, APIs, charts, reports and exports together when implementing changes.

## Feasibility

The proposed service is technically feasible for small files. The most important risks are incorrect statistical interpretations, confidential data exposure, limited server memory and weak reasons to switch from existing tools. The initial hypothesis is that transparent corrections, visible denominators and repeatable research reports will save users time. Demand remains unverified.

## Who would return for a second analysis?

Test a specific promise first. A researcher can take a messy questionnaire export to a defensible frequency table, explain every excluded row and export the result without writing a prompt. Analysts can reuse the cleaning steps. Test sales and field monitoring as comparisons.

| Existing option | Existing capability | Question for a switching test |
| --- | --- | --- |
| [Google Forms](https://support.google.com/docs/answer/2917686) and Sheets | Response summaries and spreadsheet export | Does the user need corrected categories and explicit denominators? |
| [KoboToolbox](https://support.kobotoolbox.org/creating_custom_reports.html) and [Qualtrics](https://www.qualtrics.com/en-gb/core-xm-2/survey-reporting-dashboards/) | Survey reports and dashboards | Do users repeatedly consolidate exports across tools? |
| [ChatGPT](https://help.openai.com/en/articles/8437071-data-analysis-with-chatgpt) and [Julius](https://julius.ai/pricing) | File analysis, charts and explanations | Would a repeatable workflow save checking and prompting time? |
| [Power BI](https://www.microsoft.com/en-us/power-platform/products/power-bi) | Interactive business reporting | Can an occasional user reach a trusted chart with less setup? |

These alternatives establish product overlap. Local adoption, retention and willingness to pay remain unknown.

### Pricing experiments

Offer useful cleaning and charts free. Compare a ₦1,000 one-off advanced report with ₦1,500/month for students and ₦5,000/month for professionals. Test interest before charging. Candidate paid benefits include Word reports, saved projects, reproducible Python and larger files (25/100 MB only after load testing). At ₦2,000 average, 20 paying users yield ₦40,000 gross monthly before costs. This is scenario arithmetic.



## Setup timing

Use the [Phase 1 checklist](proposed-features.md#phase-1-setup) for exact configuration and verification. Start with the existing GitHub repository, Cloudflare Pages and one Render service. Keep uploads temporary. Workers AI uses the same Cloudflare account in Phase 8. Saved projects, authentication and object storage wait until Phase 12. Package names below are design options, not services to subscribe to.

## Online architecture and operating budget

Keep the familiar React client. Choose Python over an all-MERN implementation for direct use of statistical libraries and one API boundary. Node runs frontend tooling. Express would duplicate API responsibilities. PostgreSQL fits linked projects, runs and transformations. Delay persistence until users need it.

| Layer | Initial decision |
| --- | --- |
| UI | React, TypeScript, Vite, Tailwind, shadcn/ui, TanStack Table and Query, Axios, Apache ECharts |
| API | FastAPI and Pydantic validate inputs and structured operations |
| Processing | DuckDB for CSV and aggregations, read-only OpenPyXL for Excel, Pandas and NumPy for bounded transformations, SciPy and Statsmodels when warranted |
| Optional persistence | Supabase Auth and PostgreSQL for owner-scoped projects, runs, steps, metrics and reports. Private R2 or Supabase Storage for opt-in files |
| Deployment | Cloudflare Pages static client, Render Python service, optional Workers AI. Provider subdomains. No client-side secret |

### Processing path

Select file → validate type, content and expanded limits → select sheet and row meaning → profile all rows → preview and approve changes → calculate and reconcile → render charts and export. Associate every result with source version, approved steps, filters and metric definition. Cache by owner and that combination. Recalculate dependent views after changes. Style and filter interactions need no model calls.

Start with a single bounded job at a time. Reject excess jobs with retry advice. Report progress, timeouts and interrupted sessions. Use isolated temporary directories, clean up on success, failure and expiry, and test restart behaviour. Add a durable queue and separate workers only for workloads that require recovery. Evaluate [DuckDB-Wasm](https://duckdb.org/docs/stable/clients/wasm/overview) in a Web Worker for local CSV summaries. Test on low-memory phones and request permission before moving data to a server.

### AI contract

For “Which department has the highest average salary?” accept a validated operation such as
`{"group":"department","measure":"salary","aggregate":"mean","order":"desc","limit":1}`.
Resolve fields against the approved schema. Reject unknown operations, raw SQL and code. Handle ties and missing salaries explicitly. Only send approved, minimized aggregates after permission. Require metric references, validate all numbers and fall back to deterministic text on quota exhaustion, mismatch, timeout or refusal. Treat headers, cells and survey text as untrusted data.

### Pilot boundaries and cost

Start with 5 MB CSV or 2 MB XLSX, 25,000 rows, 100 columns and 500,000 cells, whichever binds first. Add expanded byte and execution ceilings before accepting archives. Reject macros and external execution, neutralize spreadsheet formulas in exports, isolate sessions, rate limit and omit file contents from logs. Default to deletion after processing, with a proposed 30-minute idle expiry for temporary sessions. Give users immediate deletion. Verify deletion and cross-user isolation before real uploads.

Aim for $0/month excluding labour, connectivity and optional domain. No automatic paid upgrades. Recheck provider terms before rollout.

- [Pages](https://developers.cloudflare.com/pages/functions/pricing/) serves static assets free. Functions have separate limits.
- [Render Free](https://render.com/docs/free) has temporary storage, 750 shared hours/month and sleeps after 15 idle minutes. Allow roughly a minute to wake. [Compute](https://render.com/pricing) reference prices are $7/month for 512 MB always-on or $25 for 2 GB. Benchmark peak memory before upgrading.
- [Workers AI](https://developers.cloudflare.com/workers-ai/platform/pricing/) planning allowance is 10,000 neurons/day. At 4,119 and 34,868 neurons per million input and output tokens, 2,000 in and 500 out cost about 25.67 neurons per call. Roughly 389 calls/day before retries. Cap at five questions and two reports per person daily, enforce a global budget and measure real consumption.
- Rough planning ranges per month are $0–10 controlled beta, $15–50 early public, $50–200+ growing usage. Reprice storage, transfers, compute and inference using actual usage. An illustrative ₦1,600/$ makes $25 equal ₦40,000. Refresh exchange rates before purchases.

Further reading: [DuckDB memory](https://duckdb.org/docs/current/guides/performance/how_to_tune_workloads), [Excel streaming](https://openpyxl.readthedocs.io/en/latest/optimized.html), [upload controls](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html), [prompt injection](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html).

## Operating assumptions

The earlier example of five model calls per analysis implies roughly 77 analyses per day within the illustrative AI allowance alone. The server may saturate earlier. Cache results by dataset version, user, approved changes and filters. Keep AI credentials on the server. Benchmark before increasing quotas.

At the illustrative exchange rate above, $7, $15, $25, $50 and $100 correspond to ₦11,200, ₦24,000, ₦40,000, ₦80,000 and ₦160,000. At ₦2,000 average monthly revenue per paying user, 50, 100 and 500 paying users would yield ₦100,000, ₦200,000 and ₦1 million gross respectively. These are planning examples, not forecasts.
