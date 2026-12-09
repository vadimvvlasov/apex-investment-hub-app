# research/ — THROWAWAY sandbox (A0.6b, issue #9, protocol `pr-0.3`, D-017)

Never import from `domain/` or production code; nothing in production imports this. All data and output is
`RESEARCH — optimistic, survivorship-biased; not product data`. Raw data and snapshots live in `data/`
(gitignored); only manifests, hashes and the report go to `docs/parameter-research/results/`.

```bash
uv sync
uv run pytest                                   # tests (synthetic data only, labelled)
uv run ruff check src tests
uv run python -m apexres.cli fetch --build b1   # resumable, fail-closed fetch (yfinance) into data/builds/b1
uv run python -m apexres.cli second-pass --build b1   # optional 2nd fetch for `revised` bar counts
uv run python -m apexres.cli freeze --build b1 [--with-revised]   # hashed parquet snapshot + manifest + quality report
uv run python -m apexres.cli verify --snapshot <id>               # re-hash and compare with manifest
uv run python -m apexres.cli bench --snapshot <id>                # ONE cold reference run, timing only
```

Layout: `fetch.py` / `universe.py` / `quality.py` / `snapshot.py` (data), `data.py` / `indicators.py` (panel,
NaN = unknown), `monthly.py` / `daily.py` (Phase 1-3 proxies, signals, flags, regime), `sim.py` /
`portfolio.py` / `metrics.py` (entries, exits, sizing, costs `cm-0.1`, metrics), `config.py` (search space and
reference), `runner.py` (runs + manifests), `integrity.py` (truncation re-run, same-close, SMA null,
reproducibility).

## A0.6l Phase 1 coverage probe (`src/apexres/pit/`)

Measures how much of a point-in-time S&P 500 / S&P 400 membership can be priced from free sources. Builds no
snapshot and runs no analysis. Raw downloads and the per-symbol Yahoo log go to `probe/a06l/work/` (gitignored); the
compact `probe/a06l/manifest.json` and `yahoo_status.json` (existence facts only: rows, first/last bar) are committed.
Alpha Vantage `LISTING_STATUS` needs `ALPHAVANTAGE_API_KEY` in the repo-root `.env` (gitignored, never printed).

```bash
uv run python -m apexres.pit.run sources   # fetch + hash membership/listing sources (pinned commits / revid)
uv run python -m apexres.pit.run yahoo     # resumable yfinance probe of every historical member symbol
uv run python -m apexres.pit.run report    # per-date coverage + manifest
```
