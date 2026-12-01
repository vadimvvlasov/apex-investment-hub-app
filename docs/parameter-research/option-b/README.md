# A0.6i — Free survivorship-reduced research data (protocol §7 Option B, free sources only)

**Date:** 2026-12-01 · **Issue:** #16 · **Type:** research (evaluation + decision brief) · **Status:** evaluation only.

> **Evaluation only. Prices and terms must be re-checked before purchase or use.** Nothing was bought, registered or
> downloaded. Every vendor or source fact below comes from a public page, cited by key `[Sx]` (§9). §9 gives the URL
> and access date for each key. Where a public page says nothing, the cell says `not stated publicly`. Where a page
> could not be read, the cell says `not verifiable`. **This is not legal advice.** Every licence reading marked `unclear`
> is for the PO to confirm with the source owner.

Scope, as amended by the PO answers at G1 of #16
(https://github.com/vadimvvlasov/apex-investment-hub-app/issues/16, comment "PO answers at G1"), which take precedence
over the groomed body:

- **Free sources only.** Paid vendors are not evaluated (answer 1). The "paid candidates" and "cheapest tier"
  criteria are therefore read as "free candidates" and "free tier".
- **The repository will be private** (answer 4). Publishing derived results is therefore not an exclusion criterion.
  Licence terms are still recorded: personal use, storage, redistribution, and automated access.
- **Free reconstructions of historical index membership are core rows** (answer 2).
- **The coverage target is U0-equivalent**: historical S&P 500 and S&P MidCap 400 members, including delisted names
  (answer 3).
- **No vendor contact, no account or API-key registration, no data downloads** (answer 5). Public pages and
  documentation only.
- **D-018 is a separate new decision**, recorded in follow-up **A0.6k (#27)**. The snapshot, the new protocol version
  and the re-runs belong to follow-up **A0.6l (#28)** (answer 6).

Reference for comparison: snapshot `snap-20261201-aaa4b532` (U0, 903 tickers). Only its metadata is used here, from
`docs/parameter-research/results/manifests/K.jsonl`.

---

## 1. Evaluation criteria (requirements list)

`must` / `nice` is an `APEX-PROPOSAL`. The PO may re-grade any row. No threshold is set.

| ID | Criterion | Spec ref | Grade |
|---|---|---|---|
| R1 | Delisted US common stocks with Daily price history up to the delisting date | `04` §2 Backtest ("Delisted stock inclusion…"); `00` §12.1 ("delisted securities / survivorship bias treatment"); protocol §6.1 row "Delisted stocks…" | must |
| R2 | Delisting date, plus a reason or delisting return if available | `04` §2 Backtest; `00` §12.1; `00` §10.1 Instrument fields `is_active`, `listing_date`, `delisting_date` | must (date) / nice (reason, return) |
| R3 | Historical **S&P 500** membership as of each date | protocol §4.1 (U0); `00` §12.1 ("universe membership as-of date"); `04` §2 Backtest | must |
| R4 | Historical **S&P MidCap 400** membership as of each date | protocol §4.1 (U0 = S&P 500 + S&P 400); PO G1 answer 3 (U0-equivalent) | must |
| R5 | History depth: development 2000-01..2017-12 and hold-out 2018-01+ | protocol §4.2 | must |
| R5w | Warm-up data from 1990-01 or earlier | protocol §4.2 ("target"), §4.5 (derivation rules when data differs) | nice |
| R6 | Daily OHLCV with raw prices plus split and dividend adjustment (factors or both series), so both D-006 modes are possible | protocol §3.10; `02` §4 (no silent mixing); D-006 (OPEN) | must |
| R7 | Stable instrument id across ticker changes, so membership can be joined to prices | `02` §4 (instrument id); protocol §7.1 | must |
| R8 | Provenance and timestamps (source id, bar end, ingestion time) | `02` §4; protocol §7.1, §6.2 | must (the sandbox can record ingestion time itself) |
| R9 | Benchmark: S&P 500 total return or a proxy | protocol §4.1 | must |
| R10 | Bulk or API access that can produce a frozen, hashed local snapshot | protocol §6.1 ("Identical snapshot → identical output"), §6.2 | must |
| R10v | Source-side versioning (revision ids, vintages) | protocol §6.2 (`provider_version`) | nice |
| R11 | Licence allows personal research use and local storage. Recorded as well: redistribution, automated access, what happens when access ends | `02` §8; D-017 caveat (b); PO G1 answer 4 | must (personal use + storage) |
| R12 | Cost: free | PO G1 answer 1 | must |

---

## 2. Candidate screen

Each cell is `yes`, `no`, `partial` or `unknown`, followed by the source key. Every key in §9 carries its URL and access
date (2026-12-01). "Repo evidence" means a file in this repository (path given). It is not a public statement by the
source.

### 2.1 Price sources (R1, R2, R5, R6, R7, R8, R9, R10, R11, R12)

| Criterion | P1 Yahoo Finance via `yfinance` (current D-017 source) | P2 Stooq | P3 Tiingo free ("Starter") | P4 Alpha Vantage free tier |
|---|---|---|---|---|
| R1 delisted price history | unknown: `not stated publicly` [S1][S2][S3] | unknown: `not verifiable` [S4] | unknown: `not stated publicly` (product page: "Each day we add newly issued tickers"; nothing on delisted) [S6][S7] | unknown: `not stated publicly` for time-series endpoints [S10] |
| R2 delisting date / reason | unknown: `not stated publicly` [S1][S3] | unknown: `not verifiable` [S4] | unknown: `not stated publicly` [S6] | partial: listing-status endpoint, see M7 [S10] |
| R5 dev + hold-out depth | yes for currently listed names. Repo evidence: U0 snapshot warm-up from 1980-01-02, 903/903 fetched (`results/manifests/K.jsonl`) | unknown: `not verifiable` [S4] | yes: "30+ Years" on Starter [S5]; "Data going back from 1962" [S7] | no on the free tier: "The "full" outputsize is available to premium keys" [S10] |
| R5w warm-up ≤ 1990 | yes for long-listed names (repo evidence, same manifest) | unknown [S4] | yes [S5][S7] | no (free tier) [S10] |
| R6 raw + split/div adjustment | partial: provider-computed adjustment, recomputed retroactively (protocol §7, Option A row). Yahoo does not state raw-series or factor availability publicly [S1][S3] | unknown [S4] | yes: "Both raw prices and adjusted prices are available"; `divCash`, `splitFactor` [S6] | partial: raw daily is free; `TIME_SERIES_DAILY_ADJUSTED` "is a premium API function" [S10] |
| R7 stable id across ticker changes | unknown: ticker-keyed, `not stated publicly` [S2] | unknown [S4] | unknown: `not stated publicly` [S6] | unknown: `not stated publicly` [S10] |
| R8 provenance / timestamps | partial: the sandbox records fetch time and library version (repo evidence: manifest `as_of`, `provider_version`); source-side provenance `not stated publicly` | unknown [S4] | partial: `not stated publicly` beyond date fields [S6] | partial: `not stated publicly` [S10] |
| R9 benchmark (S&P 500 TR) | yes: repo evidence, manifest `benchmarks: SP500_TR` | unknown [S4] | unknown: `not stated publicly` | unknown: `not stated publicly` |
| R10 frozen local snapshot | partial: technically done (repo evidence, `snap-20261201-aaa4b532`), but see R11 | unknown [S4] | **no**: Starter "may not write, save, archive, back up, or otherwise retain Tiingo Data in any persistent or durable storage" [S8 §1.6(a)] | no: "standard API usage limit (25 API requests per day)" [S11]; full history is premium [S10] |
| R10v source versioning | no: `not stated publicly` | unknown [S4] | unknown | unknown |
| R11 licence | unclear: see §3 [S1][S2] | unknown: `not verifiable` [S4] | personal use yes, storage no on Starter [S5][S8] | personal non-commercial yes [S12 §2a]; storage `not stated publicly` [S12] |
| R12 free | yes through the unofficial API. Official CSV download "is available with a Yahoo Finance Gold subscription" [S3] | unknown [S4] | yes, with limits: 50 req/h, 1000 req/day, 500 unique symbols/month, 1 GB/month [S5] | yes, 25 req/day [S11] |
| Needs account / key | no for `yfinance` [S2] | `not verifiable` [S4] | yes (account) [S5] | yes ("Get Free API Key", [S12 §3]) |
| **Verdict** | **Viable for listed names; delisted coverage unknown.** Status quo under D-017. | **Not assessable** from public pages. Only a manual browser check or a probe in A0.6l could assess it. | **Excluded**: R10 fails under ToS §1.6(a). | **Excluded for prices**: R5 and R10 fail on the free tier. Listing status is kept as M7. |

P2 note: on 2026-12-01, `https://stooq.com/db/h/` and `https://stooq.com/db/` returned only "This site requires
JavaScript to verify your browser" to automated reading [S4]. No Stooq fact is asserted here.

### 2.2 Membership and listing-lifecycle sources (R2, R3, R4, R5, R7, R10, R11, R12)

| Source | R3 S&P 500 by date | R4 S&P 400 by date | Coverage start | R2 delisting date | R7 ticker changes | R10 bulk / R10v versioning | R11 licence | R12 / key |
|---|---|---|---|---|---|---|---|---|
| M1 Wikipedia "Historical components of the S&P 500" (revid 1387311792, 2026-11-23) [S17] | partial: change table with Added / Removed / Reason. The article itself says "Between January 1, 1963, and December 31, 2014, 1,186 index components were replaced"; my count of dated rows up to 2014 is about 136 (estimate, see note) → **incomplete before ~2015** | no | 1976 (earliest rows); sparse before 2007 (estimate) | no (index removal ≠ delisting) | no: editor note "Company name changes and ticker changes are not changes to the index and should not be in this table" [S17] | yes: page wikitext; yes: revision ids | CC BY-SA 4.0 [S20]; automated use must not be "abusive or disruptive" [S21 §4] | free / no key |
| M2 Wikipedia "List of S&P 400 companies", section "Selected past and announced changes…" (revid 1386547802, 2026-11-19) [S18] | no | partial: earliest row "January 13, 2012" (CRI replaces NDN). "Selected" in the heading → completeness not claimed | **2012-01-13** | no | no: "Company name changes or ticker changes are not changes to the index" [S18] | yes / yes (revid) | CC BY-SA 4.0 [S20][S21] | free / no key |
| M3 GitHub `fja05680/sp500` [S22] | yes (point-in-time list) with stated caveats: "there may be some missing symbols for those first 5 years"; "Wikipedia shows "Selected Changes" not all changes" | no: `not stated publicly` | 1996 ("runs from 1996 to 2019", updated since from Wikipedia) | partial: `sp500_ticker_start_end.csv` gives first/last date **in the index**, not delisting | partial: "Even if the company was not removed but the symbol changed, you sell" (a ticker change looks like a removal) | yes (CSV in git); yes (git history; last push 2026-09-07) | MIT [S22]. The original history came from the book *Trading Evolved*; the README mentions Norgate Data as the book's data → upstream rights `unclear — PO to confirm` | free / no key |
| M4 GitHub `hanshof/sp500_constituents` [S23] | partial: "historical S&P 500 index membership from 1996 til present". The historical source is `not stated publicly`; the script only appends today's Wikipedia list | no | 1996-01-02 | no | no: `not stated publicly` | yes / git history; last push **2025-08-24** (stale) | MIT [S23]; upstream `not stated publicly` | free / no key |
| M5 GitHub `unliftedq/index-constitution` [S24] | yes: `constituents_at("sp500", date)`; source "Wikipedia: List of S&P 500 companies" | no: README datasets are CSI 300, CSI 500, S&P 500, NASDAQ-100, Dow 30 | `not stated publicly` in the README | partial: event file marks `delisting` ("the old ticker was retired") | yes: event audit trail; history uses "the current canonical ticker" | yes (CSV + PyPI); git history, last push 2026-10-23 | MIT [S24]; derived from Wikipedia (CC BY-SA) → `unclear — PO to confirm` | free / no key |
| M6 SEC EDGAR [S14][S15][S16] | no | no | full indexes "from 1994Q3 through the present" [S14] | partial: Form 25 "Notification of removal from listing and/or registration" [S16]; indexes sortable "by form type" [S14]. Coverage of Form 25 per issuer is not verified | partial: submissions metadata has "current name, former name, … ticker symbols" [S15]; CIK is stable | yes: `submission.zip` refreshed nightly [S15]; no API key ("do not require any authentication or API keys") | "Anyone can access and download this information for free"; 10 req/s; declared User-Agent required [S14]. Explicit reuse licence `not stated publicly` | free / no key |
| M7 Alpha Vantage `LISTING_STATUS` [S10] | no | no | "Any YYYY-MM-DD date later than 2010-01-01 is supported" | partial: `state=delisted` returns "a list of … delisted US stocks and ETFs"; returned columns `not stated publicly` in the docs | unknown | partial: CSV; 25 req/day [S11] | personal non-commercial [S12 §2a] | free / **key required** (not allowed in this task) |
| M8 S&P Dow Jones Indices press releases (`press.spglobal.com`) [S25] | partial: primary announcements with effective dates (verified for one release: "S&P MIDCAP 400 INDEX – January 13, 2012") | partial (same) | archive depth `not verifiable`. The S&P 400 index page returned HTTP 403 to automated reading | no | no | no bulk; one page per release | page shows only a "Terms of Use" link; reuse `unclear — PO to confirm` | free / no key |

Note on the M1/M2 counts: these are my own approximate counts of dated rows in the page wikitext at the revids shown.
Rows using `rowspan` may be under-counted, so read them as lower bounds. M1 dated rows per year (approx.): 2000: 7,
2001–2006: 4 in total, 2007–2014: 115, 2015–2017: 88, 2018–2026: 190. A real S&P 500 history has changes every year,
so 2000–2006 coverage in M1 is clearly incomplete.

### 2.3 Excluded candidates

| Candidate | Reason (one line) |
|---|---|
| P3 Tiingo free | ToS §1.6(a) forbids persistent storage on Starter → no frozen snapshot (R10) [S8]. |
| P4 Alpha Vantage free (prices) | Full history is premium-only and the free tier allows 25 req/day → R5 and R10 fail [S10][S11]. |
| P5 Nasdaq Data Link "WIKI Prices" | `https://data.nasdaq.com/databases/WIKIP` returned HTTP 404 on 2026-12-01 [S13]. A search-engine snippet of that page says "as of April 11, 2018 this data feed is no longer actively supported"; the page itself could not be read → `not verifiable`. Even if accurate, it cannot cover the 2018+ hold-out (R5). |
| `azarins1.github.io/SP500-history` | No download format is stated, no licence is stated, the data is sourced from CRSP (WRDS), and the page says "the data doesn't include any companies after they are delisted" [S26]. |
| Yahoo Finance official CSV download | Requires a paid Gold subscription [S3]. Out of scope under PO answer 1. |
| All paid vendors (Norgate, Sharadar, CRSP, EODHD, Polygon, …) | Not evaluated, per PO G1 answer 1 (free only). |

---

## 3. Licence summary (non-excluded candidates)

Not legal advice. Points: personal research use · local storage · derived results in this (private) repo ·
redistribution · automated access · end of access.

**P1 Yahoo Finance / `yfinance`** [S1][S2]
- Personal use: "you may not access or reuse the Services, or any portion thereof, for any commercial purpose" (§2(e)).
  `yfinance`: "the Yahoo! finance API is intended for personal use only" [S2].
- Automated access: members may not "access or collect data … from our Services using any automated means", naming
  "robots, spiders, scrapers, data mining tools", without "express, prior permission" (§2(d)(9)). **`yfinance` is an
  automated means** → `unclear — PO to confirm with Yahoo`. The PO accepted this source for personal research under
  D-017 caveat (b); this task records the clause and does not change D-017.
- Storage: you may not use content "to create any database, archive, … data feed" (§2(d)(10)) → a local snapshot is
  `unclear — PO to confirm`.
- Redistribution: "you must not reproduce, modify, … distribute" without written permission (§2(h)) → raw data stays
  out of the repo. Derived aggregates in a private repo: `unclear — PO to confirm`.
- End of access: no subscription, so `not applicable`.
- Production use (D-015, information only): these terms do not support product use.

**M1/M2 Wikipedia** [S20][S21]
- Text is under CC BY-SA 4.0: reuse, including commercial reuse, is allowed with attribution and share-alike.
  Automated use must not be "abusive or disruptive" and must follow the User-Agent and robot policies (§4, §12).
- Storage: allowed. Derived membership tables are adaptations → attribution plus share-alike if they are
  distributed. Inside a private repo: `unclear — PO to confirm` whether share-alike is triggered.
- Accuracy is not warranted (community-edited; "Selected" changes).

**M3/M4/M5 GitHub reconstructions** [S22][S23][S24]
- Code and files are MIT-licensed (permissive, attribution). Upstream rights to the facts are not settled by the MIT
  licence: M3 derives from a book plus Wikipedia, M4's history source is not stated, and M5 derives from Wikipedia →
  `unclear — PO to confirm`.

**M6 SEC EDGAR** [S14][S15]
- "Anyone can access and download this information for free." The fair-access rules are 10 requests/second and a
  declared User-Agent. An explicit reuse licence is `not stated publicly` on the pages read.

**M7 Alpha Vantage** [S12]
- "personal, non-commercial use". Commercial use includes use "on behalf of a corporation" or by people affiliated
  with investment firms (§2a). Storage and redistribution are `not stated publicly`. "Upon termination, User's access
  … shall be deactivated" (§7); what happens to stored data is `not stated publicly`.

**M8 S&P DJI press releases** [S25]
- No reuse statement appears on the release page (only a "Terms of Use" link, not read) → `unclear — PO to confirm`.

**P2 Stooq**: `not verifiable` [S4].

---

## 4. Cost

| Candidate | Public price (as listed) | Billing model | Cheapest tier that meets all `must` criteria |
|---|---|---|---|
| P1 Yahoo / `yfinance` | free via unofficial API [S2]; official download: Gold subscription, price not read [S3] | none | none: R1, R7 unknown |
| P2 Stooq | `not verifiable` [S4] | `not verifiable` | unknown |
| M1/M2 Wikipedia | free [S20] | none | n/a (membership only) |
| M3/M4/M5 GitHub | free (MIT) | none | n/a (S&P 500 only) |
| M6 SEC EDGAR | free [S14] | none | n/a (no prices) |
| M7 Alpha Vantage listing status | free tier, 25 req/day [S11] | none (free key) | n/a (no prices on free tier) |
| M8 S&P DJI releases | free to read | none | n/a |

**No free source or free combination meets all `must` criteria on public evidence.** The binding gap is R1 (delisted
price history). R4 is a second gap before 2012.

---

## 5. Fit and effort (all estimates)

Viable building blocks: P1 (prices) + M3 or M5 (S&P 500 by date) + M2 (S&P 400 changes from 2012) + M1 (cross-check)
+ M6 (delisting evidence, ids). P2 and M7 can only be assessed in a probe.

| Question | Answer (estimate) |
|---|---|
| U0 rebuildable as of each date? | **Partly.** S&P 500: yes from 1996 (M3/M5, with their caveats). S&P 400: only from 2012-01-13 (M2). **No free S&P 400 membership source was found for 2000–2011** (gap). |
| Protocol periods covered | Membership: development 2000–2011 S&P 500 only, 2012–2017 both indices; hold-out 2018+ both. Prices: listed names as in U0 today; delisted names unknown (R1). Warm-up: price-only, unchanged from U0. |
| Id mapping to `snap-20261201-aaa4b532` | The U0 snapshot took its tickers from the same Wikipedia revisions (S&P 500 revid 1384572480, S&P 400 revid 1386547802; manifest `universe_id.sources`), so today's members map 1:1 by construction. Historical tickers need ticker-change resolution: M5 event log, EDGAR CIK and former names (M6), and the CIK column on the current S&P 500 list [S19]. Yahoo symbol format (e.g. class shares) must be normalised as in U0. Unresolved names are reported, never guessed. |
| Expected snapshot size | U0 today: 903 tickers, 7,151,004 rows (manifest `data_quality.totals.rows`), `research/data/snapshots` ≈ 266 MB on disk. Distinct historical members: M1 states 1,186 S&P 500 replacements in 1963–2014 alone [S17], so a point-in-time universe adds several hundred to over a thousand names. Many of them are delisted and may not be priceable. Rough size: 1.3×–2.5× U0, depending on how many extra names have prices. |
| Fetch-adapter effort in `research/` | Rough: 2–4 working days. Membership parser and back-roll of changes (M3/M5 + M2), ticker normalisation and the EDGAR CIK join, a per-date coverage report ("members with prices / members"), and reuse of the existing `yfinance` fetch, snapshot and quality code. Plus a new protocol version (A0.6l). |

**Gaps against `must` criteria (explicit):**
- **R1:** no free source publicly states delisted price coverage. Treat it as missing until a probe in A0.6l measures it.
- **R4:** no S&P 400 membership by date before 2012-01-13.
- **R3:** the free S&P 500 reconstructions have stated gaps in their first years (M3), and their upstream
  provenance is unclear.
- **R7:** ticker-keyed sources only; mapping relies on M5 and EDGAR and will be incomplete.
- **R11:** the Yahoo ToS on automated collection and databases is `unclear`. This is unchanged from D-017.
- Data quality of the reconstructions is not verified. It is treated as a gap, not assumed to be fine.

### 5.1 How much survivorship bias each free combination removes (honest reading)

| Combination | Membership look-ahead (stocks in U0 because they later grew) | Delisted names (acquired, bankrupt, taken private) | Net |
|---|---|---|---|
| A — current U0 (D-017) | not removed | absent | survivorship-biased (current label) |
| C1 — S&P 500 by date (M3/M5, 1996+) + S&P 400 by date from 2012 (M2) + Yahoo prices | **removed for members that Yahoo can still price** (S&P 400 only from 2012) | **still missing unless Yahoo serves them (unknown, R1)** | **partial: "survivorship-reduced", not survivorship-free.** Size of the remaining bias is unknown until coverage is measured. |
| C2 — S&P 500 by date only (M3/M5) + Yahoo prices | removed for priceable members | same as C1 | partial. The universe is **not U0-equivalent** (no S&P 400), so re-runs are not "unchanged". |
| + M6 / M7 listing status | — | identifies and counts missing delisted members but adds **no prices** | measures the gap, does not close it |

Direction of the remaining bias is not assumed. Missing acquired names and missing bankrupt names push results in
opposite directions.

---

## 6. Decision brief — proposed **D-018 "Survivorship-free research dataset"**

(Format: `docs/team/pm.md` decision brief. Also posted as a comment on #16. Recorded only after the PO decides, in
**A0.6k #27**.)

**What must be decided.** Whether research gets a second, point-in-time universe built from free sources next to U0,
and if so, which combination and with which label. Or whether it stays on U0.

**What the sources confirm.** Free point-in-time S&P 500 membership exists from 1996 (M3, M5; MIT; stated caveats).
Free S&P 400 changes exist from 2012-01-13 only (M2). EDGAR offers free delisting evidence (Form 25) and stable CIKs
(M6).

**What is ambiguous.** No free price source publicly states that it covers delisted stocks (R1). Stooq could not be
read. The Yahoo ToS restricts automated collection and databases (§2(d)(9), (10)). Upstream rights of the GitHub
reconstructions are unclear.

**Options**
- **(a) Stay on Option A (U0)** with the current labels ("optimistic, survivorship-biased") and the controls already
  used (buy-and-hold U0, random-subset draws). Cost: none. Bias: unchanged.
- **(b) Wait for the D-015 production vendor or Option C** (protocol §7.2, Gate 7, #15). Cost: time (EPIC C/D/J, late
  in the backlog). Bias: removed only if that vendor provides delisted names and membership.
- **(c) Build a free survivorship-reduced dataset (combination C1)** in A0.6l. The first step is a coverage
  measurement: per date, the share of members with prices, and the count of delisted members missing, using M6/M7.
  This is reported to the PO before any re-run. C2 (S&P 500 only) is a fallback if the S&P 400 gap is judged too
  large. Cost: free plus about 2–4 days of sandbox work (estimate). Bias: partially reduced, label
  "survivorship-reduced, not survivorship-free".

**`APEX-PROPOSAL`: (c) with C1, gated by the coverage report, keeping (a)'s labels and controls.**
*Rationale:* it is the only free path to removing membership look-ahead. The coverage step shows how much bias is
actually removed before any run budget is spent. If the PO judges coverage too low (the PO sets that bar; no
threshold is proposed here), research falls back to (a) at the cost of the probe only. (b) stays open as the later
Gate 7 check. This is a proposal, not a decision.

**Impact**
- *Research data:* a second universe id (e.g. "U0-PIT") with its own snapshot and manifest. U0 and its results stay
  unchanged. The manifest `universe_id` records the membership sources and revids, and the label changes to
  "survivorship-reduced".
- *D-017:* **D-018 sits beside D-017.** It reuses D-017's free-data sandbox and caveats (b)–(d). It neither amends
  nor supersedes D-017. Caveat (a) still applies to U0.
- *D-015 (information only):* none of these sources is suitable for product use (Yahoo ToS, community-edited
  membership). D-015 is unaffected.
- *Domain model, UI, risk, golden fixtures:* none. Research only. No M-xxx / D-xxx status changes.

**What a later re-run needs (A0.6l #28).**
- A new protocol version with a point-in-time universe definition, the coverage-report rule and a PO-set run budget.
  No budget, universe threshold or trading parameter is fixed here.
- These analyses would be re-run unchanged on the new universe:
  - A0.6b reference configuration and blocks (#9);
  - the A0.6b shortlist / hold-out step, still pending a PO shortlist;
  - A0.6c H1–H6 (#20, `pr-0.4`);
  - A0.6f (#23, `pr-0.5`);
  - A0.6g (#25, `pr-0.6`).
- Each analysis is defined so it can be re-run "on a #16 universe" (`pr-0.4`/`pr-0.5`/`pr-0.6` §5).

---

## 7. No side effects

This task bought nothing and created no account, trial or API key. It contacted no vendor and downloaded no vendor
data, samples, or membership CSV files (only public HTML/wikitext pages, documentation and repository metadata were
read). It added no code. It did not change `01`, `06`, `00` §17, the protocol files, D-015 or D-017. It changed no
M-xxx / D-xxx status and introduced no threshold.

## 8. Not verified (open for A0.6l or the PO)

- Whether Yahoo / `yfinance` returns history for delisted US tickers (R1).
- Stooq coverage, adjustment, delisted names and terms (site not readable by automated tools).
- Contents and start dates of the M3/M4/M5 CSV files (not downloaded). Columns of Alpha Vantage `LISTING_STATUS`
  (needs a key).
- Depth of the S&P DJI press-release archive before 2012. Per-issuer completeness of EDGAR Form 25.
- Nasdaq Data Link WIKI status (page 404).

## 9. Sources (all accessed 2026-12-01)

| Key | Source |
|---|---|
| S1 | Yahoo Terms of Service — https://legal.yahoo.com/us/en/yahoo/terms/otos/index.html |
| S2 | `yfinance` README (legal disclaimer) — https://github.com/ranaroussi/yfinance |
| S3 | Yahoo Help "Download historical data in Yahoo Finance" — https://help.yahoo.com/kb/SLN2311.html |
| S4 | Stooq data pages — https://stooq.com/db/h/ , https://stooq.com/db/ (returned a JavaScript browser check only) |
| S5 | Tiingo pricing — https://www.tiingo.com/about/pricing |
| S6 | Tiingo End-of-Day API docs — https://www.tiingo.com/documentation/end-of-day ; general docs https://www.tiingo.com/documentation/general/overview |
| S7 | Tiingo EOD product page — https://www.tiingo.com/products/end-of-day-stock-price-data |
| S8 | Tiingo Terms of Use (§1.6, §7.3) — https://www.tiingo.com/tos/ |
| S10 | Alpha Vantage API documentation (TIME_SERIES_DAILY, TIME_SERIES_DAILY_ADJUSTED, LISTING_STATUS) — https://www.alphavantage.co/documentation/ |
| S11 | Alpha Vantage premium page (free limit) — https://www.alphavantage.co/premium/ |
| S12 | Alpha Vantage Terms of Service (§2a, §3, §7) — https://www.alphavantage.co/terms_of_service/ |
| S13 | Nasdaq Data Link WIKI Prices — https://data.nasdaq.com/databases/WIKIP (HTTP 404; status known only from a search-engine snippet) |
| S14 | SEC "Accessing EDGAR data" — https://www.sec.gov/search-filings/edgar-search-assistance/accessing-edgar-data ; https://www.sec.gov/os/accessing-edgar-data |
| S15 | SEC EDGAR APIs — https://www.sec.gov/search-filings/edgar-application-programming-interfaces |
| S16 | SEC Form 25 — https://www.sec.gov/files/form25.pdf |
| S17 | Wikipedia "Historical components of the S&P 500", revid 1387311792 — https://en.wikipedia.org/wiki/Historical_components_of_the_S%26P_500 |
| S18 | Wikipedia "List of S&P 400 companies", revid 1386547802 — https://en.wikipedia.org/wiki/List_of_S%26P_400_companies |
| S19 | Wikipedia "List of S&P 500 companies", revid 1384572480 — https://en.wikipedia.org/wiki/List_of_S%26P_500_companies |
| S20 | Wikipedia CC BY-SA 4.0 licence text — https://en.wikipedia.org/wiki/Wikipedia:Text_of_the_Creative_Commons_Attribution-ShareAlike_4.0_International_License |
| S21 | Wikimedia Terms of Use (§4, §7, §12) — https://foundation.wikimedia.org/wiki/Policy:Terms_of_Use |
| S22 | GitHub `fja05680/sp500` (README, file list, MIT, pushed 2026-09-07) — https://github.com/fja05680/sp500 |
| S23 | GitHub `hanshof/sp500_constituents` (README, `sp500.py`, MIT, pushed 2025-08-24) — https://github.com/hanshof/sp500_constituents |
| S24 | GitHub `unliftedq/index-constitution` (README, MIT, pushed 2026-10-23) — https://github.com/unliftedq/index-constitution |
| S25 | S&P DJI press release, 2012-01-09 — https://press.spglobal.com/2012-01-09-S-P-Indices-Announces-Changes-to-U-S-Indices |
| S26 | "S&P 500 Components, 1960-2025" — https://azarins1.github.io/SP500-history |

Repo evidence: `docs/parameter-research/results/manifests/K.jsonl` (snapshot `snap-20261201-aaa4b532` metadata);
`research/data/snapshots` disk size measured with `du` on 2026-12-01.
