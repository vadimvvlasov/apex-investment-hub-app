# Shared conventions (checkable)

Every agent reads this file. QA checks every item, even when the issue does not mention it.
Open a full spec only at the sections the issue's Traceability names; do not read `00`/`07` end to end.

## Methodology (`00` §0.1, §0.3, `07` §8)
- No trading threshold invented for Phase 1–4, Bull Flag, entry, ATR, stops, risk caps, regime.
- No M-xxx / D-xxx status upgraded; only a PO comment makes a decision `ACCEPTED`.
- `SOURCE-PARTIAL` / `AMBIGUOUS` rules stay configurable or manual-review.
- Short, leverage, options, broker execution off by default.
- No entry intent on Phase 3 without confirmed Phase 4.
- Only closed bars in historical signals; no lookahead.
- Research claims carry a source ref (video timestamp, PDF page, URL + access date) or say `not stated publicly`.
- Research results are labelled evidence only; survivorship and hold-out status stated.

## Data
- No mock fallback on provider error: fail closed, surface source, timestamp, reason.
- Synthetic OHLCV never presented as real history; Mock / Research / Paper / Live never mixed.
- Provenance and timestamps preserved.
- History of decisions, stops and closed trades is append-only.
- V1 Lovable code/data (`../apex-investment-hub/`) never copied as canonical.

## Code
- Domain logic framework-independent; no trading rules in UI components.
- `research/` never imports production code and vice versa.
- Tests cover normal, boundary, missing, stale, invalid input (`04` §2).
- Error and empty states understandable.
- Commands: research `cd research && uv sync && uv run pytest && uv run ruff check src tests`.
  Add frontend/backend commands here when those stacks are created.

## Git
- Branch `feature/<task-id>-<slug>` off `main`; conventional commits; PR body starts `Closes #N`.
- Never push to `main`, never merge, never close the issue (PO does).
- No secrets, stray files or generated data committed; `git status` clean after tests.

## Token hygiene
- Large result files (`docs/parameter-research/results/**/summary.json`, `*.csv`, `research/data/**`) are not read whole: query them with `jq` / `uv run python` and print only the needed values; read the result `README.md` first.
