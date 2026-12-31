# Analytics AI • MVP build plan

**Scope** — Planning only. Phase 1 is setup. The earlier discovery work is background and continues alongside setup. No software or hosting has been provisioned by this plan.

**Release goal** — A researcher opens a link, imports a permitted questionnaire export, reviews corrections, verifies a percentage and downloads a defensible report. Sales data is the second test case. The same workflow must work during an AI outage.

| Phase | Outcome | Estimated working days |
| --- | --- | --- |
| 1 | Connected development and hosting environments | 2–3 |
| 2 | Online workspace and temporary sessions | 2–3 |
| 3 | CSV, TSV and Excel import | 3–4 |
| 4 | Dataset profile and quality review | 2–3 |
| 5 | Reversible cleaning and cleaned data export | 3–4 |
| 6 | Verified calculations and survey analysis | 3–4 |
| 7 | Interactive dashboard | 3–4 |
| 8 | Optional AI explanations and questions | 3–4 |
| 9 | Downloadable reports | 2–3 |
| 10 | Reliability checks and controlled launch | 3–5 |
| 11 | Pilot and product decision | 30-day observation window |

Phases 1–10 total 26–37 focused working days. The earlier 6–8 week estimate assumes roughly five such days per week. Allow more calendar time for a part-time schedule, external approvals and rework. Phase 11 includes a separate return-use measurement.

## Phase 1 Setup

### 1A. Accounts and responsibilities

| Item | What the account owner does | Why it matters |
| --- | --- | --- |
| [GitHub](https://github.com/Iyio-dev/analytics-ai) | Existing public repository is ready. Keep main as the release branch. Give collaborators only the access their work needs. | Version history, code review and a common source for both deployments |
| [Cloudflare](https://dash.cloudflare.com/) | Use an existing account or create one. Allow Pages to read this repository. Create the Pages project once the frontend exists. | Hosts the website and supplies its HTTPS address |
| [Render](https://dashboard.render.com/) | Use an existing account or create one. Connect this repository and select a free Python web service after the API exists. | Runs the Python calculations and receives uploads |
| [Workers AI](https://developers.cloudflare.com/workers-ai/get-started/rest-api/) | Use the same Cloudflare account. Wait until Phase 8 to create the Workers AI token and copy the account ID into Render. | Adds narrative explanations without making calculation dependent on a model |
| Analyst | Prepare one synthetic survey and a sales workbook from [the examples](work-recap.md). Independently calculate expected results in a spreadsheet. | Supplies an answer key before implementation |

No new account is necessary if an existing one has access. Keep credentials in provider settings. Never paste tokens into issues, chat, source control or a browser build. Use free service addresses. No paid domain, card-funded AI API, separate Express server, MongoDB cluster or persistent storage is planned for the temporary-session pilot.

### 1B. Developer tools

The developer can use a cloud workspace with a terminal or a laptop. Students and analysts using the finished product need only a browser and internet access.

| Tool | Use | Check |
| --- | --- | --- |
| Git | Clone, branch and review changes | `git --version` |
| Node.js 24 LTS and npm | Run Vite, install frontend packages and compile React | `node --version` and `npm --version` |
| Python 3.12 and pip | Run FastAPI and install analytics libraries in an isolated environment | `python --version` and `python -m pip --version` |
| VS Code or a browser editor | Edit and debug both projects | Open the repository root |
| Browser developer tools | Inspect requests, layout and errors | Open Network and Console |

Use the [Vite guide](https://vite.dev/guide/) for frontend compatibility. Pin the same Node release on Pages and in development, and the same Python patch release on Render and in development. Below is a proposed first implementation sequence. The folders do not exist yet. Skip cloning if the workspace already contains the repository.

```sh
git clone https://github.com/Iyio-dev/analytics-ai.git
cd analytics-ai
git switch -c phase-1-setup
npm create vite@latest frontend -- --template react-ts
cd frontend
npm install
npm run build
cd ..
mkdir backend
cd backend
python -m venv .venv
```

On Windows substitute `py -3.12` for `python` when creating the environment. In PowerShell use `.\.venv\Scripts\Activate.ps1`. On Linux or macOS use `source .venv/bin/activate`. Run the next commands inside backend with the environment active.

```sh
python -m pip install fastapi uvicorn pydantic
python -m pip freeze > requirements.txt
```

Create `backend/main.py` with a FastAPI instance named `app`, a `GET /health` route returning `{"status":"ok"}` and CORS middleware reading the allowed frontend origins. Build a React status page that calls this route. Commit the lockfile and pinned requirements. Before staging files, ignore real environment files, virtual environments, node_modules, dist, caches, uploads, exports and private datasets. Keep a sample environment file with placeholders only.

Run `uvicorn main:app --reload --port 8000` from backend and `npm run dev` from frontend in separate terminals. Verify the API directly and from the status page. Add a repeatable frontend build check and a Python health test with pytest and HTTPX. Run those checks before merging the setup branch.

### 1C. Configuration

These are proposed application variable names. The application must read and validate them. Use local environment files for development and provider settings for deployment.

| Setting | Location | Purpose and starting value |
| --- | --- | --- |
| `VITE_API_BASE_URL` | frontend/.env.local and Pages | Local `http://localhost:8000` or the public Render HTTPS origin. This value is visible to users. |
| `ALLOWED_ORIGINS` | backend environment and Render | Allow the actual Vite origin, normally `http://localhost:5173`, in development. In production use the exact Pages origin. No wildcard for private session requests. |
| `AI_ENABLED` | Backend only | Start with `false`. Missing configuration keeps calculations available. |
| `CLOUDFLARE_ACCOUNT_ID`, `CLOUDFLARE_API_TOKEN`, `AI_MODEL` | Render only for the hosted AI integration | Phase 8 account, scoped credential and tested model identifier. Never prefix these with VITE_. |
| `SESSION_TTL_MINUTES`, `MAX_ACTIVE_JOBS` | Backend only | Start with 30 idle minutes and one analytical job. |
| `MAX_CSV_MB`, `MAX_XLSX_MB`, `MAX_ROWS`, `MAX_COLUMNS`, `MAX_CELLS` | Backend only | Start with 5, 2, 25000, 100 and 500000. Apply CSV limits to TSV. Verify limits before accepting uploads. |

### 1D. Connect both deployments

1. Push the reviewed setup to main. For [Render](https://render.com/docs/deploy-fastapi), choose Web Service, Python, branch main, root `backend`, build `pip install -r requirements.txt`, start `uvicorn main:app --host 0.0.0.0 --port $PORT` and health path `/health`. Render supplies PORT. Select free compute and disable paid add-ons. Confirm HTTPS health returns 200 and copy the service origin.
2. In [Cloudflare Pages](https://developers.cloudflare.com/pages/configuration/build-configuration/) import the GitHub project, select main, root `frontend`, build `npm run build` and output `dist`. Set VITE_API_BASE_URL to the Render origin before building. Copy the production Pages origin.
3. Set ALLOWED_ORIGINS on Render to the Pages origin without a path or trailing slash. Redeploy the backend. Rebuild Pages after a frontend environment change. Keep preview environments separate from production data.
4. Test the Pages address in a fresh browser on a laptop and phone. Inspect the health request, retry after a cold start and verify that an unapproved browser origin is denied access to the response. Check logs for errors and secrets. Record the working URLs, commit and checks in the work recap.

**Done when** a clean checkout builds, tests pass, both deployments are reachable and the hosted page displays the live API status with AI disabled. This proves connectivity. Uploads and reports come in later phases.

## Phase 2 • Workspace and sessions

- Build a responsive home screen, sample option, upload area, progress indicator, errors, retry and delete controls. Use Tailwind for styling and optional shadcn/ui components for forms and dialogs.
- Issue a short-lived opaque session credential. Keep it in browser memory and send it in the authorization header. Check ownership for every job, preview, result and download. Do not put credentials in URLs. Limit request rates.
- Use isolated temporary working folders. Explain that refresh, expiry or service restart can end a session. Delete files on explicit removal, failure or expiry. Keep one backend process for the in-memory pilot.

**Done when** two sessions cannot read each other's results and expired sessions lead to a clear restart option.

## Phase 3 • Import and preview

- Add python-multipart for uploads, DuckDB for delimited files and read-only OpenPyXL for XLSX. Start with UTF-8 CSV, then TSV and single-sheet selection from workbooks. Accept Google Forms, Microsoft Forms and Kobo exports through those formats.
- Validate signatures, bytes, expanded workbook size, row and cell limits, timeouts and malformed input. Refuse macros and external execution. Handle duplicate headers, delimiters, dates and leading zeros. Show sheet names and let users select the header and row meaning.
- Preview a bounded sample, clearly distinguish it from full-file processing and expose progress or a retryable busy response.

**Done when** IDs such as 001 survive import, a workbook summary is never double-counted, and oversized or malformed files fail without leaving temporary data behind.

## Phase 4 • Data profiling

- Count rows, columns, missing values, distinct values and possible duplicates over the full accepted file. Identify types, units, ranges, unusual values and incomplete periods. Display affected rows in a searchable TanStack Table.
- Ask one focused question when ambiguity changes the result. Show the original values and an explanation before suggesting corrections.

**Done when** the survey shows six rows, one repeated submission and one blank answer. Zero remains distinct from a blank. Profiling leaves the original intact.

## Phase 5 • Cleaning and reusable transformations

- Preview trimming, category merging, type conversion, date normalization and confirmed duplicate removal. Offer missing-data choices. Flag outliers for review. Never silently fill answers or discard extremes.
- Record each approved operation, affected rows and before/after counts. Support undo, reset and spreadsheet-safe CSV and XLSX export. Use Pandas or NumPy only for transformations that benefit from them and fit memory limits.

**Done when** excluding the confirmed repeat leaves five rows, normalized cities split 3/2, undo restores six rows and the downloadable data matches the selected version.

## Phase 6 • Verified analysis

- Implement totals, counts, frequency tables, valid percentages, averages, median, spread, group comparisons, monthly growth, Likert distributions and cross-tabs. Apply the [analysis contract](features.md). Include denominators, filters, units and source version with each metric.
- Handle missing answers, small groups, multi-select questions, ties, incomplete periods and zero comparison bases. Use independently checked regression fixtures for every critical result.

**Done when** the survey yields 3/4 or 75% after exclusion and 4/5 or 80% after undo. The two sales months reconcile to ₦1,000 and ₦1,200 with 20% growth. Empty groups show no valid responses.

## Phase 7 • Dashboard

- Use ECharts for charts and accessible tables for the equivalent values. Show one leading finding, supporting counts, quality warnings and the cleaning history. Choose charts according to the [screen guidance](features.md).
- Use one request client such as Axios and TanStack Query for request state and caching. Key results by session, source, approved steps, filters and metric. Invalidate dependent results after edits. Changing a colour must never trigger AI.

**Done when** changing the city or undoing a correction updates all affected cards, tables and charts together on phones and desktops. This is the first usable end-to-end analytics preview.

## Phase 8 • AI explanations and questions

- Configure the backend credentials from Phase 1. Select a supported model and test a small synthetic request before enabling AI. Measure usage, impose a global daily limit and apply the proposed per-user or temporary-session limits in [notes](notes.md).
- Request permission before sending minimized aggregates. Treat cells and column labels as untrusted text. Convert questions into validated operations, calculate on the server and compare each narrative figure with a metric reference.
- Reject unknown columns, arbitrary code and unsupported conclusions. Use template summaries when disabled, timed out, rate limited or inconsistent.

**Done when** a question about the highest group average returns verifiable evidence, a fabricated column is rejected, and switching off the provider leaves analysis and exports usable.

## Phase 9 • Reports and exports

- Generate an HTML report with print-to-PDF, editable Word output using python-docx, PNG charts and the Phase 5 data exports. Include objectives, scope, methodology, cleaning log, figures, limitations, next action and reproducibility details.
- Build all outputs from one frozen analysis version. Warn if the dashboard has changed since generation. Test long tables, page breaks, Unicode and currency symbols.

**Done when** the PDF, Word file and dashboard agree on filtered counts, totals and exclusions, including when AI is offline.

## Phase 10 • Release checks and controlled launch

- Run unit, integration and browser tests for upload through export and deletion. Test simultaneous sessions, expired tokens, damaged workbooks, provider outages, restart recovery, slow networks and low-memory phones. Measure peak memory and time at every file limit. Lower limits if necessary.
- Show a privacy notice explaining processing location, expiry, external AI choices and deletion. Verify temporary cleanup, upload limits, access checks and log redaction before accepting real data.
- Recheck quotas and hosting suitability. Review the release commit, retain a known working rollback version, deploy and repeat the survey and sales examples on the live addresses. Record failure rates, processing time and AI use without raw data.

**Done when** all critical benchmark results match, no session can retrieve another's data, rollback is tested and a participant can complete the flow unaided. Keep the launch controlled while measuring demand.

## Phase 11 • Validation and next decision

Use the [field guide](work-recap.md) to compare the MVP with participants' existing workflows. Track completion, exports, verified time savings and a second dataset within 30 days. Use voluntary follow-up for repeat use without persistent accounts. Separate willingness to pay from actual payments.

**Done when** the team records sample size, failures, dissenting evidence, operating cost and a decision to expand, revise or stop. Avoid treating interview feedback as paid demand.

## Later phases • Conditional on demand

| Phase | Trigger | Work and verification |
| --- | --- | --- |
| 12 • Saved projects | Users repeatedly need to resume analyses | Add Supabase Auth, PostgreSQL for projects and runs, and private R2 or Supabase Storage if files must persist. Configure sign-in redirects, server secrets, row-level policies, retention and deletion. Verify access boundaries, restore and deletion with two accounts. |
| 13 • Advanced statistics | Analysts request a specific method | Add SciPy and Statsmodels for reviewed tests, intervals, reliability and regression. Validate study design, assumptions and known results before release. |
| 14 • Additional sources and scale | Observed import failures or volume justify expansion | Prioritize JSON, Parquet, SPSS, Stata, Sheets, database/API connectors and PDF extraction by demand. Benchmark browser DuckDB-Wasm, bounded queues and worker recovery against actual workloads. |
| 15 • Reproducibility and commercial options | Users request repeatable handoffs or demonstrate payment demand | Consider notebooks, PowerPoint, explicitly approved GitHub exports without private data, and pricing trials. Validate reproducibility, entitlements and cost per job. |

Forecasting, scikit-learn models, native apps, collaboration and autonomous agents remain uncommitted. Revisit each only with a user problem and a measurable benefit.

Engineering owns implementation, hosting and performance. The analyst owns definitions, independent calculation checks, statistical suitability and interviews. Both review release results.
