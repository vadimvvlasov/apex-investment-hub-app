# Protocol bump `pr-0.7` — A0.6l (point-in-time universe U0-PIT, survivorship sensitivity re-runs)

| | |
|---|---|
| **Task** | A0.6l, Phase 2 (issue #28, PR #32). Parent protocols: [`protocol.md`](protocol.md) `pr-0.3`, [`protocol-pr-0.4.md`](protocol-pr-0.4.md), [`protocol-pr-0.5.md`](protocol-pr-0.5.md), [`protocol-pr-0.6.md`](protocol-pr-0.6.md) (content of all four unchanged; this file adds a universe, a control arm and a re-run plan, nothing else). |
| **Status** | `APEX-PROPOSAL`, **revision 3** (revision 2 = PO Gate 2 amendments applied; revision 3 = QA FAIL fixes, [PR #32 comment 7549824021](https://github.com/vadimvvlasov/apex-investment-hub-app/pull/32#issuecomment-7549824021)). Approved by PO at Gate 2 with amendments, except the open items in §0 item 13 ([#28 comment 7549717073](https://github.com/vadimvvlasov/apex-investment-hub-app/issues/28#issuecomment-7549717073)); revision 2 applied those amendments and the Phase 2 QA notes ([PR #32 comment 7548315327](https://github.com/vadimvvlasov/apex-investment-hub-app/pull/32#issuecomment-7548315327)). Any further PO edit = new revision. |
| **Prepared** | 2026-12-09 |
| **Binding input** | D-018 (ACCEPTED); PO Gate 1 decision (#28 comment 7548206790); PO Gate 2 decision (#28 comment 7549717073); PO answers on #28 (free Alpha Vantage key, A0.6b re-run = in-sample sweep only, Phase 3 moves to A0.6m). Evidence: [`option-b/coverage-report.md`](option-b/coverage-report.md). |

> **This bump accepts no threshold, upgrades no M-xxx status and closes no D-xxx decision** (`00` §0.1). It sets no
> coverage bar. Every number below is either a Phase 1 measurement, copied from a parent protocol, or computed from
> the PO's Gate 2 grid (§6). Reporting grids and column choices are `APEX-PROPOSAL (no source value)`, descriptive,
> and decide nothing. Evidence only. D-015 stays OPEN. No snapshot is built and no analysis is run in A0.6l.

Sections of this file are `pr-0.7 §n`; `§n` without a file name refers to `protocol.md` (`pr-0.3`).

**Mandatory label string** (every table, CSV, page and manifest of U0-PIT and of the control arm):

> "U0-PIT: survivorship-reduced, not survivorship-free; S&P 500 only. Evidence only; hold-out 2018+ closed. A U0 vs U0-PIT difference mixes removal of membership look-ahead with the exclusion of the S&P 400; the U0 restricted to current S&P 500 members arm separates the two only descriptively."

## pr-0.7 §0. Binding decisions

| # | Item | Decision (source) | Applied in |
|---|---|---|---|
| 1 | Combination | **C2**: S&P 500 membership by date + Yahoo/`yfinance` prices; S&P 400 not part of U0-PIT (PO Gate 1) | §1, §2 |
| 2 | Coverage bar | none; per-year coverage reported with every result (PO Gate 1) | §3, §5 |
| 3 | Purpose | "the A0.6l re-runs are a directional sensitivity check of the U0 conclusion" (PO Gate 1) | §7 |
| 4 | EDGAR Form 25 | not used (PO Gate 1) | §2 |
| 5 | A0.6b re-run | in-sample sweep only; no shortlist, no hold-out (PO comment on #28) | §6 |
| 6 | Membership source | "M3 primary, M5 cross-check" (PO Gate 2, 1) | §2 |
| 7 | Control arm | "add U0 restricted to its current S&P 500 members (existing data) to isolate the S&P 400 effect. No frozen-membership U0-PIT arm." (PO Gate 2, 2) | §6, §7 |
| 8 | Verdicts and noise | "Per-analysis verdicts are descriptive, not pooled with the U0 family. Report excess over controls next to absolute figures; use the random-subset control spread as descriptive noise reference. Add the universe-confound sentence to §7 and the mandatory label string." (PO Gate 2, 3) | §7, label string |
| 9 | Run budget | "same grid as the U0 runs, excluding shortlist-dependent A0.6b blocks D and K; keep block H (reproducibility). x2 arms (U0-PIT + U0∩S&P500 control). Engineer states the resulting run count in the protocol." (PO Gate 2, 4) | §6 |
| 10 | Snapshot date and hold-out cut | "Snapshot date = build date. Stored prices cut at 2017-12-31; last-bar dates after 2017 may be used for listing-status labelling only (no prices)." (PO Gate 2, 5) | §2, §3 |
| 11 | Terms | "ToS: accepted for private local research only; data never committed or redistributed (as D-017)." (PO Gate 2, 6) | §3 |
| 12 | Version number | `pr-0.7` is the number that `pr-0.5` §0 and `pr-0.6` §0 reserved for #17 (A0.6e, not running). Those older lines are not edited (precedent: `pr-0.6` §0 item 2). If #17 runs it takes the next free number (`pr-0.8`). | this file |
| 13 | **PO to confirm: run ceiling** | The per-arm cap (1,307) and the two-arm total (2,614) exceed the 800 reference ceiling stated in the parent protocols. The engineer reads that ceiling as per-protocol (U0 precedent: 755 + 221 + 125 + 209 = 1,310 runs under four parents). **The PO has not confirmed this reading.** | §6, §9 |
| 14 | **PO to confirm: first-bar dates** | Decision 10 allows last-bar dates after 2017 for labelling. §2 also stores first-bar dates (used for the `starts_after` reason); these are dates only, no prices, and go beyond the PO wording. | §2, §9 |

## pr-0.7 §1. Scope

- New universe id **U0-PIT** ("point-in-time S&P 500, C2"). **U0 (903 tickers, snapshot `snap-20261201-aaa4b532`) and all earlier results stay unchanged.** U0-PIT is a second universe next to U0 (D-018).
- Control arm **U0-SP500** = the existing U0 snapshot restricted to its current S&P 500 members (503 symbols, Wikipedia revid 1384572480, per the U0 run manifests). The committed manifests hold only the count and revid; the ticker list is read from the stored universe of snapshot `snap-20261201-aaa4b532` (gitignored `research/data/snapshots`), and A0.6m verifies count and revid before use. No new data is fetched for it.
- Label on every table, CSV, page and manifest: the mandatory label string above. Research only, never product data, no import between `research/` and production, no mock or synthetic fallback.
- Out of scope: S&P 400 membership by date, a frozen-membership U0-PIT arm, Option C / paid data, Gate 7, any default or threshold derived from results, any change to D-015 / D-017 / D-018 or an M-xxx status.

## pr-0.7 §2. Definition of U0-PIT (C2)

**Membership as of date `t`** = the S&P 500 members on `t` from the membership source below. For monthly decisions, `t` is the date the existing engine uses for the decision (closed bars only, no look-ahead; the as-of date is never later than the decision bar).

**Membership sources (decision 6).** Primary **M3**; cross-check **M5**. All files pinned by commit and hashed (`coverage-report.md` §2):

| Role | Source | Pin | sha256 |
|---|---|---|---|
| Primary | M3 `fja05680/sp500`, `S&P 500 Historical Components & Changes (Updated).csv` | commit `a2430f2af0c79ddf0748e91de11bdeb1616ab5a7` | `36326709d46d6cd25834de5df457b16f5f96fad3a06b9beac28f7b88aa0b0d54` |
| Cross-check | M5 `unliftedq/index-constitution`, `history/sp500.csv` | commit `b724386d375f281fa693032772221f0d2e2a144f` | `6823181de5fbb85cddfdf2484a1cf6b557f44ea01be04bbea7bedeb8a6367dd2` |
| Cross-check (events, labelling) | M5 `event/us.csv` | same commit `b724386d...` | `dab37f60a004bb52a9072fd973e3dd79f94048779ba33d191ce21c7821368cc4` |
| Listing-status labelling only | Alpha Vantage `LISTING_STATUS` (live API, not pinnable) | none | sha256 of each response recorded in the manifest at build time |

Phase 1 facts for the choice (not a quality judgement): M3 has 487 / 497 / 505 members at 1996-01-02 / 2005-12-31 / 2017-12-31 and M5 has 376 / 456 / 502; which list is closer to the true index was not verified (`coverage-report.md` §6). M5 is reported next to M3 (membership count and priced share per year) and builds no second universe. Alpha Vantage and the M5 events file are used only to label missing members, never to select members.

**Instrument keys and tickers.** Yahoo symbol format as in U0 (`.` replaced by `-`). Ticker changes are not resolved (M3 treats a ticker change as removal plus addition): a symbol the provider does not know is a missing member (§4), not guessed or mapped by hand. EDGAR Form 25 (M6) is not used (decision 4).

**Price source.** Yahoo/`yfinance`, same fetch, quality and adjustment handling as U0 (D-017). Benchmarks: the two benchmarks of `protocol.md` §4.1 (S&P 500 total return and S&P 500 price index), with the tickers used in the U0 runs: `^SP500TR` and `^GSPC` (`research/src/apexres/universe.py` `BENCHMARKS`; U0 results `results/README.md` §3).

**Development period only; hold-out cut (decision 10).** Development 2000-01..2017-12 and warm-up as in `protocol.md` §4.2. Yahoo returns the full history in one response. The snapshot build keeps and stores only bars dated **<= 2017-12-31**; bars after that date are discarded when the response is read and are never written, loaded into a panel or used by any decision. The date of a symbol's last bar after 2017 may be stored as a label field and used **for listing-status labelling only** (`ends_before`, delisting evidence), never for prices, signals or filters. **Engineer extension, PO to confirm (§0 item 14):** the first-bar date is likewise stored and used for labelling only (`starts_after`); it is a date, not a price. The **2018+ hold-out is closed**: not opened. (Phase 1 read only first/last bar dates and row counts into committed files; each Yahoo response, including bars after 2017, was held in memory transiently while those dates were computed, and no price was stored or analysed; the Phase 1 report is not edited.)

## pr-0.7 §3. Snapshot rules (build is Phase 3, issue A0.6m)

- Frozen, hashed snapshot with its own id. **Snapshot date = build date** (decision 10). Manifest records: universe id `U0-PIT`, membership files with commit/revid and sha256 (§2), Alpha Vantage response sha256, price source and `yfinance` version, per-symbol status (`ok` / `no_data` / `error`, rows kept, first and last stored bar, label-only last-bar date), per-year coverage (§5), the missing-members list (§4), timestamps, code version. Data itself is not committed (`docs/tasks.md`).
- **Fails closed:** a source that is unreachable, returns an unexpected format, or whose hash differs from the pin stops the build. A symbol that errors (as opposed to `no_data`) is retried and, if it still errors, the build stops (resumable); it is never counted as "no data".
- Because there is no coverage bar, **low coverage does not stop the build or a run**; it is reported (§5) and flagged in every result. This is a reporting rule, not a threshold.
- **Terms (decision 11):** accepted for private local research only; the data is never committed or redistributed (as D-017). The committed manifest holds existence facts and hashes, no prices.
- The Alpha Vantage key is read from the env (`ALPHAVANTAGE_API_KEY`), never committed, logged or printed.

## pr-0.7 §4. Members without prices

- A member at `t` is **priced at `t`** iff its stored Yahoo bar range contains `t` (the Phase 1 rule, applied to bars <= 2017-12-31 for development-period dates). Otherwise it is **missing at `t`** with a reason: `no_data`, `starts_after`, `ends_before`.
- **Missing members are never filled**: no synthetic bars, interpolation, substitute ticker, carry-forward or mock. They are not entry candidates at `t` and are listed in the manifest per date with reason and any listing-status evidence.
- A position open when its instrument's data ends is handled by the existing engine rule for data end (as in U0); reported, not repaired.
- The share of members missing is a **result attribute**, reported per year (§5); it never decides whether a run is included.
- **Remaining-bias caveat (direction not assumed, `option-b/README.md` §5.1).** Delisted members that Yahoo does not serve are absent, which removes some acquired and some bankrupt names; these push results in opposite directions. A ticker reused by another company can attach the wrong series (a diagnostic counts suspected cases). The size of the remaining bias is **not measured**. U0-PIT is survivorship-reduced, not survivorship-free.

## pr-0.7 §5. Per-year coverage reporting

Every results page, README and CSV for U0-PIT carries a table for each calendar year of the development period (grid = 31 December plus the first as-of date; `APEX-PROPOSAL`, no source value):

| Column | Meaning |
|---|---|
| members | S&P 500 members at the as-of date (M3; M5 count alongside) |
| priced / share priced | members whose stored Yahoo bar range contains the date |
| missing by reason | `no_data`, `starts_after`, `ends_before` |
| missing by listing evidence | AV delisted, M5 delisting event, none |
| suspected reused tickers | priced members flagged by the reused-ticker diagnostic |
| members that left the index later, and how many are priced | survivorship-relevant group |

Results are read **next to** this table. No coverage level makes a result valid or invalid.

## pr-0.7 §6. Re-run set, control arm and run count (decisions 5, 7, 9)

Each analysis is re-run **unchanged** (code, configurations, hypotheses, controls, verdict rules, cost model `cm-0.1`, seeds, reporting) on **two arms**: **U0-PIT** and the control **U0-SP500** (§1).

| Analysis | Definition (unchanged) | Scope per arm | Runs per arm |
|---|---|---|---|
| A0.6b | `pr-0.3` §3.11, §3.12, §4.3, §5 | **In-sample sweep only**: blocks B 126, C 108, F 243, G 14, H 1, P 90, R 90, S 45, X 35 (the blocks and counts executed on U0, `results/README.md` §1). **Excluded:** block D (data basis) and block K (cost sensitivity), which depend on a PO shortlist; no shortlist step, no hold-out. **Block H kept** (reproducibility re-run of the reference). Walk-forward folds (§4.3) re-use the same runs split by window and add none. | **752** |
| A0.6c H1-H6 | `pr-0.4` §6 cap | all six hypotheses, controls and repeats as in `pr-0.4` §6 (1 + 1 + 1 + 6 + 6 + 6 + 200) | **221** |
| A0.6f | `pr-0.5` §6 cap | as in `pr-0.5` §6 (6 reference/verification + 119 new); if the S4 precondition of `pr-0.5` §3.2 is not met the ordering rows are not executed and the cap is 16 (`pr-0.5` §6) | **125** (16 if S4 not met) |
| A0.6g | `pr-0.6` §6 cap | as in `pr-0.6` §6 (5 reference/verification + 204 new) | **209** |

**Run count = cap by the parents' counting method (computed from the grid above, nothing added; not a forecast of executed runs).** Per arm: 752 + 221 + 125 + 209 = **1,307** runs (1,198 if the A0.6f S4 precondition is not met: 752 + 221 + 16 + 209). Two arms: **2,614 runs** (2,396 in the S4-not-met case). 752 = 755 executed on U0 minus the 3 executed block D and K runs (1 + 2).

Counting method: a run = one configuration x one data mode x one cost multiplier (`pr-0.3` §3.11). Runs that were "reused by identical hash" on U0 cannot be reused on a different universe, so every run is executed and counted at the cap stated in its parent protocol (the parent counts the 6 and 5 reference/verification runs already); this is the engineer's conservative counting choice, not a PO statement, and the totals are upper bounds because the reference run and similar runs are counted again in several analyses (`pr-0.3` §3.11).

**Open item (PO to confirm: run ceiling).** The totals (1,307 per arm; 2,614 for two arms; 2,396 in the S4-not-met case) exceed the 800 reference ceiling stated in `pr-0.3` §3.11 and `pr-0.4`..`pr-0.6` §6. The engineer reads that ceiling as per-protocol (the U0 precedent was 1,310 runs), and each analysis stays at or below its own parent cap, but the PO has not confirmed this reading and decision 9 does not state it. A0.6m should obtain this confirmation before its runs start. Any extra run, hypothesis, configuration or block (including the excluded D and K) needs a PO comment; the count is never raised silently. Descriptive tables and event-study tests computed from stored outputs are not strategy runs, as in the parents.

No new hypothesis, no new configuration, no changed parameter value. U0 results are not recomputed; they are read from the existing results directories for the side-by-side comparison.

## pr-0.7 §7. Reading rule for the comparison (decisions 3, 7, 8)

- The comparison is a **directional sensitivity check** of the U0 conclusion: for each analysis the report shows, side by side and with the per-year coverage table (§5): **U0, U0-SP500 (control), U0-PIT**, the direction (sign) of each headline difference and verdict component on each, and how much each figure moved.
- **Per-analysis verdicts are descriptive, not pooled with the U0 family.** The verdict rules of `pr-0.4`..`pr-0.6` are applied unchanged to produce each arm's own verdict, but these verdicts are not added to the U0 multiple-testing family, carry no new significance claim, and define no pass/fail rule for the comparison.
- **Excess over controls is reported next to absolute figures** (strategy minus the equal-weight buy-and-hold of the same arm, minus the random-subset control where the parent protocol defines it). The **spread of the random-subset control draws** is shown as a descriptive noise reference for how much a figure can move; it is not a threshold.
- **Universe confound (mandatory wording in every comparison):** "The U0 vs U0-PIT difference mixes removal of membership look-ahead with the exclusion of the S&P 400. The U0-SP500 arm holds the S&P 400 exclusion fixed: U0 minus U0-SP500 is read as the S&P 400 part, and U0-SP500 minus U0-PIT as the membership look-ahead and delisted-name part, as far as Yahoo serves delisted names. This split is descriptive and not additive." The sentence up to "S&P 400." is the PO-required confound wording; the attribution of the two differences is **engineer wording**, shown to the PO at merge. U0-PIT adds no frozen-membership arm.
- Controls recomputed per arm (equal-weight buy-and-hold over the members priced at each date, random-subset draws). Buy-and-hold on U0-PIT is itself survivorship-reduced.
- Labelling: the mandatory label string; no result is a recommendation or sets a default.

## pr-0.7 §8. Deliverables (Phase 3, new issue A0.6m)

Snapshot and manifest under `research/` (data not committed); results in `docs/parameter-research/results/a0.6l/` (README + manifest + side-by-side comparison of U0, U0-SP500, U0-PIT); commands per `docs/tasks.md`. Phase 3 is out of the scope of #28, which ends with this protocol.

## pr-0.7 §9. Notes for the reader

1. U0-PIT drops the S&P 400, so it is not "U0 made point-in-time"; §7 and the control arm exist for that reason.
2. Early-year coverage is low (M3 priced share 37.6% at 1996-01-02 and 48.4% at 2000-12-31, rising to 80.4% at 2017-12-31); with no bar, early-year results rest on a minority of members. Reading rule §5, not a threshold.
3. Terms of Yahoo (§2(d)(9),(10)), GitHub, Wikipedia and Alpha Vantage sources: the PO accepted "ToS ... for private local research only" (decision 11, general wording); the named sources are the engineer's listing. Not legal advice.
4. **PO to confirm:** run ceiling (§0 item 13, §6) and first-bar dates for labelling (§0 item 14).

## pr-0.7 §10. Change log

| Revision | Date | Change |
|---|---|---|
| 1 | 2026-12-09 | First draft for Gate 2. |
| 2 | 2026-12-09 | PO Gate 2 decisions applied (§0): M3 primary and M5 cross-check; U0-SP500 control arm; descriptive verdicts, confound wording and label string; run count 752 + 221 + 125 + 209 = 1,307 per arm, 2,614 for two arms; snapshot date = build date, stored prices cut at 2017-12-31; ToS acceptance. QA notes: M5 events file pinned and Alpha Vantage sha256 recorded at build time (§2); benchmark citation (§2); hold-out cut wording (§2); A0.6b blocks and walk-forward scope (§6); `pr-0.7` numbering note (§0 item 12). |
| 3 | 2026-12-09 | QA FAIL fixes: run ceiling reading removed as fact and listed as PO to confirm (§0 item 13, §6, §9); totals labelled as caps/upper bounds; first-bar date use flagged (§0 item 14, §2); confound attribution marked engineer wording (§7); control ticker list source stated (§1); Alpha Vantage added to §9.3. |
