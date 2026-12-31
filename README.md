# Analytics AI

An online workspace for turning messy spreadsheets into reviewable corrections, verified summaries and exportable dashboards. Working name. Phase 0 is underway. There is no deployed application yet.

## Start here

1. Run the [discovery exercise](docs/discovery.md) with a researcher or analyst. Use the examples in [phase0](phase0) and keep participant data outside Git.
2. Read the [analysis contract](docs/method.md) and [screen walkthrough](docs/screens.md). Check whether a reviewer can reconstruct the main finding.
3. See [product and market](docs/product.md), [technical decisions and budget](docs/architecture.md) and [delivery plan](docs/roadmap.md) for scope and trade-offs.
4. Follow [AGENTS.md](AGENTS.md) when changing the project.

## Verify the examples

With Python 3.10+ in a virtual environment, run `python -m pip install -r phase0/requirements.txt` and `python -m unittest discover -s phase0 -v` from the repository root. These are reference calculations on synthetic files. End users will access the planned service in a browser.

## Try the survey exercise

Download [walkthrough.html](phase0/walkthrough.html) and open it in a browser. Review a duplicate, normalize city labels, filter results and download a summary. The sample stays on the device. For the optional script checks run `node phase0/check-walkthrough.cjs` with Node 20 or later. This checks logic using simulated controls. See the [interview guide](docs/discovery.md) for the tasks.
