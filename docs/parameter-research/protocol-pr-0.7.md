# Protocol bump `pr-0.7` — A0.6l (point-in-time universe U0-PIT, survivorship sensitivity re-runs)

| | |
|---|---|
| **Task** | A0.6l, Phase 2 (issue #28, PR #32). Parent protocols: [`protocol.md`](protocol.md) `pr-0.3`, [`protocol-pr-0.4.md`](protocol-pr-0.4.md), [`protocol-pr-0.5.md`](protocol-pr-0.5.md), [`protocol-pr-0.6.md`](protocol-pr-0.6.md) (content of all four unchanged; this file adds a universe and a re-run plan, nothing else). |
| **Status** | `APEX-PROPOSAL`, revision 1, **awaiting PO Gate 2 approval**. Nothing in this file is in force until a PO comment on #28 approves it. Any PO edit = new revision. |
| **Prepared** | 2026-12-09 |
| **Binding input** | D-018 (ACCEPTED); PO Gate 1 decision on #28 (comment 7548206790): C2 (S&P 500 only), no hard coverage bar, per-year coverage reported alongside all results, re-runs are a directional sensitivity check of the U0 conclusion, no EDGAR contact; PO answers on #28 (free Alpha Vantage key, A0.6b re-run = in-sample sweep only, Phase 3 moves to A0.6m). Evidence: [`option-b/coverage-report.md`](option-b/coverage-report.md). |

> **This bump accepts no threshold, upgrades no M-xxx status and closes no D-xxx decision** (`00` §0.1). It sets no
> coverage bar and no run budget; every such item is marked **"PO decision at Gate 2"**. Reporting grids and column
> choices below are `APEX-PROPOSAL (no source value)`, descriptive, and decide nothing. Evidence only. D-015 stays OPEN.
> No snapshot is built and no analysis is run under this file until Gate 2 is passed.

Sections of this file are `pr-0.7 §n`; `§n` without a file name refers to `protocol.md` (`pr-0.3`).

## pr-0.7 §0. Binding decisions and open items

| # | Item | Source | State |
|---|---|---|---|
| 1 | Combination **C2**: S&P 500 membership by date + Yahoo/`yfinance` prices. S&P 400 is **not** part of U0-PIT | PO Gate 1 | decided |
| 2 | No hard coverage bar; per-year coverage reported with every result | PO Gate 1 | decided |
| 3 | Re-runs are a **directional sensitivity check** of the U0 conclusion, not a new test of any hypothesis | PO Gate 1 | decided |
| 4 | EDGAR Form 25 (M6) not used | PO Gate 1 | decided |
| 5 | A0.6b re-run = in-sample sweep only; no shortlist, no hold-out | PO comment on #28 | decided |
| 6 | Membership source: M3 vs M5 (or both) | pr-0.7 §2 | **PO decision at Gate 2** (proposal given) |
| 7 | Run budget (number of runs, cap) | pr-0.7 §6 | **PO decision at Gate 2** |
| 8 | Snapshot date / freeze time and who may run the build | pr-0.7 §3 | **PO decision at Gate 2** |
| 9 | Whether Yahoo ToS §2(d)(9),(10), GitHub upstream rights and Wikipedia share-alike are acceptable for a frozen local snapshot | D-017 caveat (b), coverage report §7 | **PO decision at Gate 2** (`unclear`) |

## pr-0.7 §1. Scope

- New universe id **U0-PIT** ("point-in-time S&P 500, C2"). **U0 (903 tickers, snapshot `snap-20261201-aaa4b532`) and all earlier results stay unchanged.** U0-PIT is a second universe next to U0 (D-018).
- Label on every table, CSV, page and manifest of U0-PIT: **"survivorship-reduced, not survivorship-free"**. Research only, never product data, no import between `research/` and production, no mock or synthetic fallback.
- Out of scope: S&P 400, Option C / paid data, Gate 7, any default or threshold derived from results, any change to D-015 / D-017 / D-018 or an M-xxx status.

## pr-0.7 §2. Definition of U0-PIT (C2)

**Membership as of date `t`** = the S&P 500 members on `t`, from the membership source below. For monthly decisions, `t` is the date the existing engine uses for the decision (closed bars only, no look-ahead; the as-of date is never later than the decision bar).

**Membership source (item 6).** Candidates, both pinned and hashed (`coverage-report.md` §2):

| Source | Pin | Facts from the coverage report |
|---|---|---|
| M3 `fja05680/sp500`, file `S&P 500 Historical Components & Changes (Updated).csv` | commit `a2430f2af0c79ddf0748e91de11bdeb1616ab5a7`, sha256 `36326709d46d6cd25834de5df457b16f5f96fad3a06b9beac28f7b88aa0b0d54` | 2,720 dated rows 1996-01-02..2026-08-18; 487 members at 1996-01-02, 497 at 2005-12-31, 505 at 2017-12-31; 1,209 distinct symbols; priced share 48.4% at 2000-12-31, 80.4% at 2017-12-31 |
| M5 `unliftedq/index-constitution`, `history/sp500.csv` | commit `b724386d375f281fa693032772221f0d2e2a144f`, sha256 `6823181de5fbb85cddfdf2484a1cf6b557f44ea01be04bbea7bedeb8a6367dd2` | 889 members; 376 at 1996-01-02, 456 at 2005-12-31, 502 at 2017-12-31; canonical (current) tickers; priced share 55.1% at 2000-12-31, 84.9% at 2017-12-31 |

`APEX-PROPOSAL` (PO decides): **M3 as the primary membership source**, because its member count is closer to the index's nominal size in the early years, so fewer true members are absent from the list itself; its lower priced share partly reflects that it lists more of the early, now-delisted members. **M5 as an auxiliary cross-check**, reported next to M3 (membership count and priced share per year), not used to build a second universe. M5's higher priced share is not read as better quality: it lists fewer members, and which list is closer to the true index was **not verified** (coverage report §6). If the PO prefers one source only, or M5 as primary, this section is revised. Neither choice is verified as correct; both stay labelled.

**Instrument keys and tickers.** Yahoo symbol format as in U0 (`.` replaced by `-`). Ticker changes are not resolved (M3 treats a ticker change as removal plus addition): a symbol the provider does not know is a missing member (§4), not guessed or mapped by hand.

**Price source.** Yahoo/`yfinance`, same fetch, quality and adjustment handling as U0 (D-017). Benchmarks as in `protocol.md` §4.1 (S&P 500 total return `^SP500TR` and price index `^GSPC`).

**Development period only.** Development 2000-01..2017-12 and warm-up as in `protocol.md` §4.2. **The 2018+ hold-out is closed**: not opened, not loaded into any run, and the snapshot build may not read bars after the development end for any decision. (The probe in Phase 1 stored only first/last bar dates, never prices.)

## pr-0.7 §3. Snapshot rules (build is Phase 3, after Gate 2)

- Frozen, hashed snapshot with its own id; snapshot date chosen at Gate 2 (item 8). Manifest records: universe id `U0-PIT`, membership source files with commit/revid and sha256, price source and `yfinance` version, per-symbol status (`ok` / `no_data` / `error`, rows, first and last bar), per-year coverage (§5), the missing-members list (§4), timestamps, code version. Data itself is not committed (`docs/tasks.md`).
- **Fails closed:** a source that is unreachable, returns an unexpected format, or whose hash differs from the pin stops the build. A symbol that errors (as opposed to `no_data`) is retried and, if it still errors, the build stops (resumable); it is never counted as "no data".
- Because there is no coverage bar (decision 2), **low coverage does not stop the build or a run**; it is reported (§5) and flagged in every result. This is a reporting rule, not a threshold.
- Alpha Vantage `LISTING_STATUS` (free key from the env, never committed or logged) may be used for listing-status labelling of missing members only, as in the coverage report. Not used to select members.

## pr-0.7 §4. Members without prices

- A member at `t` is **priced at `t`** iff its Yahoo bar range contains `t` (the Phase 1 rule). Otherwise it is **missing at `t`** with a reason: `no_data` (provider has nothing), `starts_after` (history begins after `t`), `ends_before` (history ends before `t`).
- **Missing members are never filled**: no synthetic bars, no interpolation, no substitute ticker, no carry-forward, no mock. They are not candidates for entry at `t` and are listed in the manifest per date with their reason and any listing-status evidence.
- A position that is open when its instrument's data ends is handled by the existing engine rule for data end (as in U0); it is reported, not repaired.
- The share of members missing is a **result attribute**, reported per year (§5); it is never used to include or exclude a run.
- **Remaining-bias caveat (direction not assumed, `option-b/README.md` §5.1).** Delisted members that Yahoo does not serve are absent, which removes some acquired and some bankrupt names; these push results in opposite directions. A ticker reused by another company can attach the wrong series (a diagnostic counts suspected cases, `coverage-report.md` §5). The size of the remaining bias is **not measured**. U0-PIT is survivorship-reduced, not survivorship-free.

## pr-0.7 §5. Per-year coverage reporting (PO Gate 1 decision 2)

Every results page, README and CSV for U0-PIT carries a table, for each calendar year of the development period (grid = 31 December plus the first as-of date; `APEX-PROPOSAL`, no source value):

| Column | Meaning |
|---|---|
| members | S&P 500 members at the as-of date (primary source; M5 count alongside) |
| priced / share priced | members whose Yahoo bar range contains the date |
| missing by reason | `no_data`, `starts_after`, `ends_before` |
| missing by listing evidence | AV delisted, M5 delisting event, none |
| suspected reused tickers | priced members flagged by the recycled-ticker diagnostic |
| members that left the index later, and how many are priced | survivorship-relevant group |

Results are read **next to** this table. No coverage level makes a result valid or invalid; the table tells the reader how much of the membership the result rests on.

## pr-0.7 §6. Re-run set and budget

**Re-run set** (each analysis run **unchanged** — same code, configurations, hypotheses, controls, verdict rules, cost model `cm-0.1`, seeds and reporting — on U0-PIT instead of U0):

| Analysis | Definition (unchanged) | Scope on U0-PIT |
|---|---|---|
| A0.6b | `protocol.md` (`pr-0.3`) §3, §4.3, §5; reference configuration and blocks | **In-sample sweep only** (development period). **No shortlist step and no hold-out** (PO answer); the shortlist is decided by the PO after A0.6l results |
| A0.6c H1-H6 | `protocol-pr-0.4.md` | all six hypotheses, unchanged |
| A0.6f | `protocol-pr-0.5.md` | unchanged |
| A0.6g | `protocol-pr-0.6.md` | unchanged |

No new hypothesis, no new configuration, no changed parameter value. U0 results are not recomputed; they are read from the existing results directories for the side-by-side comparison.

**Run budget (item 7): PO decision at Gate 2.** This file states no number of runs and no cap. The PO sets, at Gate 2: the total cap, and whether every configuration of A0.6b's sweep is re-run or a PO-named subset. Counting convention proposed (no number): one run = one configuration x one data mode x one cost multiplier (`pr-0.3` §3.11); a run is reused only when its output hash is identical, which is not possible across universes, so no run from U0 counts as reused.

## pr-0.7 §7. Reading rule for the comparison (PO Gate 1 decision 3)

- The comparison U0 vs U0-PIT is a **directional sensitivity check** of the U0 conclusion: for each analysis, the report states, side by side and with the per-year coverage table, whether the direction (sign) of each headline difference and each verdict component is the same on U0-PIT as on U0, and by how much each figure moved.
- **No pass/fail rule, no significance claim and no new multiple-testing family are defined here.** Verdict rules of `pr-0.4`..`pr-0.6` are applied unchanged for each analysis' own verdict; the U0 vs U0-PIT reading is descriptive.
- Controls as in the parent protocols (equal-weight buy-and-hold of the universe, random-subset draws), recomputed on U0-PIT; buy-and-hold on U0-PIT is computed over the members priced at each date, which is itself survivorship-reduced.
- Labelling: "evidence only; survivorship-reduced, not survivorship-free; hold-out 2018+ closed; no result is a recommendation or sets a default."

## pr-0.7 §8. Deliverables (Phase 3, issue A0.6m, after Gate 2)

Snapshot and manifest under `research/` (data not committed); results in `docs/parameter-research/results/a0.6l/` (README + manifest + side-by-side comparison); the same commands as `docs/tasks.md`. Out of this file's scope; listed so the PO can approve scope at Gate 2.

## pr-0.7 §9. Points for PO attention when approving (Gate 2)

1. Membership source: M3 primary with M5 as cross-check (proposal), M5 primary, or one only (item 6).
2. Run budget and A0.6b sweep scope, full or subset (item 7).
3. Snapshot date (item 8) and acceptance of the Yahoo, GitHub and Wikipedia terms for a frozen local copy (item 9).
4. U0-PIT drops the S&P 400, so it is a different universe from U0, not "U0 made point-in-time"; the comparison confounds membership look-ahead removal with the loss of mid-caps. The report must say so (§7). Whether a size-matched control is wanted is a PO decision and is **not** proposed here.
5. The coverage of early years is low (37.6-48.4% at 1996-2000 for M3); with no bar, early-year results rest on a minority of members. Reading rule §5, not a threshold.

## pr-0.7 §10. Change log

| Revision | Date | Change |
|---|---|---|
| 1 | 2026-12-09 | First draft for Gate 2. Takes `pr-0.7`, the name the earlier files reserved for a possible #17 (#17 takes the next free number if it runs). |
