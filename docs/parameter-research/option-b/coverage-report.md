# A0.6l Phase 1 - coverage report (PO GATE 1)

**Date:** 2026-12-09 · **Issue:** #28 (Part of; Phase 1 only) · **Type:** research · **Status:** evidence for the PO decision. No snapshot built, no analysis re-run.

> Label for every number below: **survivorship-reduced, not survivorship-free**. Research evidence only, not product data (D-018, D-017 caveats (b)-(d)). The hold-out (2018+) was not opened: only membership and the existence of price history (first and last bar, row count) were read, never prices or returns.

This report contains no coverage threshold, no recommended numeric bar and no run budget. Choosing C1 vs C2, the coverage bar, or fallback (a) is the PO's decision (D-018).

## 1. What was measured

Combinations (definitions: `option-b/README.md` §6, D-018):

- **C2** = S&P 500 membership by date (M3 or M5, 1996+) + Yahoo/`yfinance` prices.
- **C1** = C2 + S&P 400 membership by date (M2, from 2012-01-13 only) + Yahoo prices. Before 2012-01-13 no free S&P 400 membership was found in the sources read, so C1 before that date contains only the S&P 500 part (S&P 400 absent, not estimated).

Method (code: `research/src/apexres/pit/`, manifest: `research/probe/a06l/manifest.json`, per-symbol status: `research/probe/a06l/yahoo_status.json`):

1. Download and hash the membership/listing sources (pinned commits / revid, table in §2).
2. Build membership as of each date: M3 = latest row with date <= as-of; M5 = opt-in <= as-of < opt-out; M2 = today's S&P 400 list (revid 1386547802, the same revision U0 used) rolled back through the dated change rows.
3. Probe every distinct symbol that was ever a member in any of these (1,955 symbols) with `yfinance` 1.8.0 (`Ticker.history(period="max", auto_adjust=False)`, one request per symbol, resumable log). Result per symbol: `ok` (history returned; rows, first bar, last bar recorded), `no_data` (provider says no data / possibly delisted / empty), or `error`. Outcome: 1284 ok, 671 no_data, 0 error.
4. **Priced** at an as-of date = the symbol's Yahoo bar range contains that date. A symbol with no data, or whose history starts after the date, is counted missing. Yahoo history that starts later can be a different company that now uses the ticker (not checked per symbol).
5. Listing-status evidence for missing members: Alpha Vantage `LISTING_STATUS` delisted list (M7) and M5 `delisting` events. EDGAR Form 25 (M6) could not be run (§4).

As-of dates are a reporting grid (source start date, then each 31 December), not a threshold. Monthly dates were not computed.

## 2. Sources (URL, access date)

| Key | Source | Pin | Accessed (UTC) | sha256 (raw download, not committed) |
|---|---|---|---|---|
| M3 | https://github.com/fja05680/sp500, file `S&P 500 Historical Components & Changes (Updated).csv` (MIT) | commit `a2430f2a...` (pushed 2026-09-07) | 2026-12-09 | `36326709d46d6cd2...` |
| M5 | https://github.com/unliftedq/index-constitution, `history/sp500.csv`, `event/us.csv` (MIT) | commit `b724386d...` (pushed 2026-10-23) | 2026-12-09 | `6823181de5fbb85c...` / `dab37f60a004bb52...` |
| M2 | https://en.wikipedia.org/wiki/List_of_S%26P_400_companies (CC BY-SA 4.0) | revid 1386547802 | 2026-12-09 | `b5424bfb1d036054...` |
| M7 | https://www.alphavantage.co/documentation/ `LISTING_STATUS` (`state=active`, `state=delisted`), free key from env | none (live API) | 2026-12-09 | `d97e56472a53b2f9...` (delisted) |
| P1 | Yahoo Finance via `yfinance` 1.8.0 (https://github.com/ranaroussi/yfinance) | live | 2026-12-09 | per-symbol log, existence facts only |
| M6 | SEC EDGAR (https://www.sec.gov/search-filings/edgar-search-assistance/accessing-edgar-data) | - | 2026-12-09 | not run (see §4) |

Full hashes: `research/probe/a06l/manifest.json`. The API key was read from the repo-root `.env` (gitignored); it is not in any committed file, log or this report.

## 3. Headline findings

**yfinance on delisted tickers (README §8 item 1): verified, and mostly it does not serve them.**

- Named probe of well-known delisted names: LEH, BSC, ABK, GRA, HPH, RAD, ABMD, SIVB, FRC, CTXS, TWTR, ATVI, XLNX, CELG, MON, LLTC, AGN, KRFT, TWX, RTN, SBL, FDO, JDSU, AMCC, NOVL all returned `no_data`. (`DELL` returned history starting 2016-08-17, i.e. the post-2016 Dell Technologies, not the pre-2013 S&P 500 member.) ENE and WCOM were not in the sources' symbol lists and were not probed.
- M5 `delisting` event symbols probed: 99 (111 listed; 12 are not in any membership list used and were not probed). 5 returned history; all 5 have first and last bar in 2026 (CMA, QRVO, ANSS, WBD, FII), so they are reused or newly listed tickers rather than the delisted company's history. 94 returned `no_data`.
- Alpha Vantage delisted stocks that were members of some list used: 456 symbols, 92 (20.2%) returned Yahoo history. For 92 of them with an AV delisting date, 75 have a Yahoo last bar after that delisting date (probably a different company on a reused ticker), 17 do not.
- M3 symbols that were ever S&P 500 members: 1209; Yahoo history for 772 (63.8%). Of the 503 current members: 503 ok. Of the 706 that are no longer in the latest M3 row: 269 ok (38.1%), 437 no_data. Some of the removed names that are priced changed ticker or are reused tickers, so this share is an upper reading of true delisted coverage; some `no_data` names are still listed under a new ticker (M3 treats a ticker change as a removal).

**Per-date coverage** (share of point-in-time members with a Yahoo bar range containing the date; full yearly tables in §5). Selected as-of dates:

| As-of | C2 / M3 (S&P 500) | C2 / M5 (S&P 500) | S&P 400 / M2 | C1 = M3 + M2 | C1 = M5 + M2 |
|---|---|---|---|---|---|
| 1996-01-02 | 183/487 (37.6%) | 181/376 (48.1%) | n/a (before source start) | n/a (before source start) | n/a (before source start) |
| 2000-12-31 | 238/492 (48.4%) | 231/419 (55.1%) | n/a (before source start) | n/a (before source start) | n/a (before source start) |
| 2005-12-31 | 272/497 (54.7%) | 272/456 (59.7%) | n/a (before source start) | n/a (before source start) | n/a (before source start) |
| 2010-12-31 | 327/497 (65.8%) | 337/493 (68.4%) | n/a (before source start) | n/a (before source start) | n/a (before source start) |
| 2012-01-13 | n/a (before source start) | n/a (before source start) | 243/431 (56.4%) | 576/915 (62.9%) | 587/913 (64.3%) |
| 2015-12-31 | 374/502 (74.5%) | 391/498 (78.5%) | 262/418 (62.7%) | 636/920 (69.1%) | 653/916 (71.3%) |
| 2017-12-31 | 406/505 (80.4%) | 426/502 (84.9%) | 290/416 (69.7%) | 696/921 (75.6%) | 715/917 (78.0%) |
| 2020-12-31 | 444/505 (87.9%) | 458/504 (90.9%) | 333/407 (81.8%) | 777/912 (85.2%) | 789/909 (86.8%) |
| 2025-12-31 | 490/503 (97.4%) | 493/503 (98.0%) | 382/400 (95.5%) | 872/903 (96.6%) | 875/903 (96.9%) |

Members that left the index later are the survivorship-relevant group. Example, S&P 500 / M3 at 2000-12-31: 290 later-removed members, 49 priced; at 2010-12-31: 218 and 56; S&P 400 / M2 at 2012-01-13: 322 and 139 (columns in §5). The count of members that left the index and are priced does not prove they are the original companies (see recycled-ticker diagnostic).

## 4. README §8 items

| Item | Status |
|---|---|
| Does Yahoo / `yfinance` return history for delisted US tickers (R1)? | **Verified** (this probe; §3). Mostly no: delisted names return `no_data`; the few `ok` among known delistings are reused tickers. |
| Stooq coverage, adjustment, delisted names, terms | **Not verifiable.** `https://stooq.com/db/h/` still returns only a JavaScript browser check to an automated client (2026-12-09). Not probed. |
| Contents and start dates of M3 / M4 / M5 CSV files | M3 **verified**: 1996-01-02 first row, 2,720 dated rows to 2026-08-18, 1,209 distinct symbols. M5 **verified**: 889 members, earliest opt-in 1957-03-04 (S&P 500 only; no S&P 400); events file has 111 `delisting`, 26 `ticker_change`, 1 `name_change`. M4 (`hanshof/sp500_constituents`, stale) **not examined** (out of this probe). |
| Columns of Alpha Vantage `LISTING_STATUS` (key needed) | **Verified:** `symbol,name,exchange,assetType,ipoDate,delistingDate,status`. Delisted file stock delisting dates range 1997-04-01 to 2026-12-08; it lists one row per symbol (a reused ticker keeps one row, so an old company can be missing under its ticker). Gives delisting dates, no prices. |
| Depth of the S&P DJI press-release archive before 2012 | **Not verifiable / not attempted** (page returned HTTP 403 to automated reading on 2026-12-01; not retried). |
| Per-issuer completeness of EDGAR Form 25 | **Not verifiable.** SEC fair access requires a declared contact in the User-Agent. A generic research User-Agent got HTTP 403 ("Undeclared Automated Tool") on 2026-12-09, and the project's UA must not carry personal contact details without the PO's say-so. M6 is therefore not used in any number here. It is an open input for the PO (§8). |
| Nasdaq Data Link WIKI status | **Not verifiable.** `https://data.nasdaq.com/databases/WIKIP` still returns HTTP 404 (2026-12-09). |

## 5. Per-date coverage tables

Columns: Priced = Yahoo bar range contains the date. "Priced but suspect recycled" = priced members whose symbol Alpha Vantage lists as delisted while Yahoo's last bar is later than that delisting date, or that M5 lists as a retired (delisted) symbol: Yahoo's series is probably a different company. This diagnostic is incomplete (Alpha Vantage delisting dates only appear from 1997 and carry one row per symbol), so the true number of wrong matches may be higher; the direction of the effect on any result is not assumed. "Members that left the index later" = members at that date not constituents today.

### 5.1 C2 variant 1: S&P 500, M3 (1996+)
| As-of | Members | Priced | Share priced | No Yahoo data | Yahoo starts later | Priced but suspect recycled | Members that left the index later | of those priced |
|---|---|---|---|---|---|---|---|---|
| 1996-01-02 | 487 | 183 | 37.6% | 210 | 94 | 2 | 336 | 42 |
| 1996-12-31 | 488 | 187 | 38.3% | 206 | 95 | 2 | 334 | 44 |
| 1997-12-31 | 488 | 207 | 42.4% | 196 | 85 | 3 | 318 | 48 |
| 1998-12-31 | 493 | 218 | 44.2% | 199 | 76 | 3 | 312 | 48 |
| 1999-12-31 | 492 | 228 | 46.3% | 193 | 71 | 4 | 301 | 47 |
| 2000-12-31 | 492 | 238 | 48.4% | 185 | 69 | 3 | 290 | 49 |
| 2001-12-31 | 496 | 245 | 49.4% | 187 | 64 | 2 | 289 | 50 |
| 2002-12-31 | 494 | 253 | 51.2% | 177 | 64 | 2 | 279 | 50 |
| 2003-12-31 | 494 | 257 | 52.0% | 174 | 63 | 2 | 276 | 51 |
| 2004-12-31 | 495 | 260 | 52.5% | 177 | 58 | 2 | 272 | 49 |
| 2005-12-31 | 497 | 272 | 54.7% | 172 | 53 | 2 | 267 | 54 |
| 2006-12-31 | 497 | 283 | 56.9% | 165 | 49 | 2 | 259 | 56 |
| 2007-12-31 | 497 | 300 | 60.4% | 155 | 42 | 3 | 251 | 62 |
| 2008-12-31 | 498 | 307 | 61.7% | 151 | 40 | 4 | 237 | 54 |
| 2009-12-31 | 499 | 321 | 64.3% | 145 | 33 | 3 | 226 | 55 |
| 2010-12-31 | 497 | 327 | 65.8% | 137 | 33 | 3 | 218 | 56 |
| 2011-12-31 | 497 | 337 | 67.8% | 127 | 33 | 4 | 210 | 57 |
| 2012-12-31 | 497 | 346 | 69.6% | 121 | 30 | 3 | 200 | 55 |
| 2013-12-31 | 497 | 352 | 70.8% | 117 | 28 | 3 | 196 | 56 |
| 2014-12-31 | 499 | 359 | 71.9% | 114 | 26 | 3 | 191 | 56 |
| 2015-12-31 | 502 | 374 | 74.5% | 100 | 28 | 3 | 179 | 57 |
| 2016-12-31 | 506 | 393 | 77.7% | 92 | 21 | 3 | 166 | 58 |
| 2017-12-31 | 505 | 406 | 80.4% | 82 | 17 | 2 | 149 | 53 |
| 2018-12-31 | 505 | 417 | 82.6% | 72 | 16 | 2 | 138 | 53 |
| 2019-12-31 | 505 | 433 | 85.7% | 61 | 11 | 4 | 116 | 45 |
| 2020-12-31 | 505 | 444 | 87.9% | 50 | 11 | 4 | 103 | 43 |
| 2021-12-31 | 505 | 452 | 89.5% | 42 | 11 | 6 | 93 | 42 |
| 2022-12-31 | 503 | 468 | 93.0% | 25 | 10 | 8 | 71 | 39 |
| 2023-12-31 | 503 | 475 | 94.4% | 18 | 10 | 10 | 54 | 30 |
| 2024-12-31 | 503 | 483 | 96.0% | 12 | 8 | 12 | 36 | 20 |
| 2025-12-31 | 503 | 490 | 97.4% | 5 | 8 | 12 | 16 | 8 |

### 5.2 C2 variant 2: S&P 500, M5 (opt-in/opt-out intervals)
| As-of | Members | Priced | Share priced | No Yahoo data | Yahoo starts later | Priced but suspect recycled | Members that left the index later | of those priced |
|---|---|---|---|---|---|---|---|---|
| 1996-01-02 | 376 | 181 | 48.1% | 139 | 56 | 1 | 228 | 43 |
| 1996-12-31 | 378 | 185 | 48.9% | 139 | 54 | 1 | 228 | 45 |
| 1997-12-31 | 392 | 200 | 51.0% | 140 | 52 | 1 | 228 | 45 |
| 1998-12-31 | 404 | 211 | 52.2% | 141 | 52 | 1 | 229 | 45 |
| 1999-12-31 | 412 | 223 | 54.1% | 140 | 49 | 2 | 228 | 48 |
| 2000-12-31 | 419 | 231 | 55.1% | 141 | 47 | 2 | 226 | 47 |
| 2001-12-31 | 426 | 239 | 56.1% | 140 | 47 | 3 | 225 | 48 |
| 2002-12-31 | 439 | 251 | 57.2% | 140 | 48 | 3 | 226 | 48 |
| 2003-12-31 | 444 | 256 | 57.7% | 140 | 48 | 3 | 226 | 48 |
| 2004-12-31 | 450 | 263 | 58.4% | 140 | 47 | 3 | 226 | 49 |
| 2005-12-31 | 456 | 272 | 59.7% | 139 | 45 | 3 | 225 | 50 |
| 2006-12-31 | 465 | 284 | 61.1% | 139 | 42 | 3 | 225 | 52 |
| 2007-12-31 | 472 | 300 | 63.6% | 132 | 40 | 4 | 220 | 55 |
| 2008-12-31 | 482 | 318 | 66.0% | 128 | 36 | 6 | 214 | 57 |
| 2009-12-31 | 489 | 329 | 67.3% | 125 | 35 | 5 | 211 | 58 |
| 2010-12-31 | 493 | 337 | 68.4% | 121 | 35 | 5 | 207 | 58 |
| 2011-12-31 | 494 | 347 | 70.2% | 113 | 34 | 6 | 199 | 58 |
| 2012-12-31 | 496 | 358 | 72.2% | 108 | 30 | 5 | 189 | 57 |
| 2013-12-31 | 495 | 369 | 74.6% | 101 | 25 | 5 | 182 | 60 |
| 2014-12-31 | 496 | 375 | 75.6% | 99 | 22 | 5 | 176 | 59 |
| 2015-12-31 | 498 | 391 | 78.5% | 84 | 23 | 5 | 163 | 60 |
| 2016-12-31 | 501 | 411 | 82.0% | 74 | 16 | 5 | 146 | 59 |
| 2017-12-31 | 502 | 426 | 84.9% | 63 | 13 | 4 | 128 | 54 |
| 2018-12-31 | 502 | 438 | 87.2% | 52 | 12 | 4 | 116 | 54 |
| 2019-12-31 | 505 | 451 | 89.3% | 45 | 9 | 6 | 100 | 48 |
| 2020-12-31 | 504 | 458 | 90.9% | 37 | 9 | 6 | 89 | 45 |
| 2021-12-31 | 504 | 465 | 92.3% | 29 | 10 | 8 | 79 | 43 |
| 2022-12-31 | 502 | 475 | 94.6% | 17 | 10 | 9 | 63 | 39 |
| 2023-12-31 | 502 | 480 | 95.6% | 12 | 10 | 10 | 49 | 31 |
| 2024-12-31 | 503 | 486 | 96.6% | 9 | 8 | 11 | 35 | 22 |
| 2025-12-31 | 503 | 493 | 98.0% | 3 | 7 | 12 | 18 | 12 |

### 5.3 S&P 400, M2 (from 2012-01-13; back-rolled from the current list; "Selected past and announced changes", so completeness is not claimed)
| As-of | Members | Priced | Share priced | No Yahoo data | Yahoo starts later | Priced but suspect recycled | Members that left the index later | of those priced |
|---|---|---|---|---|---|---|---|---|
| 2012-01-13 | 431 | 243 | 56.4% | 145 | 43 | 4 | 322 | 139 |
| 2012-12-31 | 427 | 241 | 56.4% | 146 | 40 | 4 | 318 | 136 |
| 2013-12-31 | 424 | 246 | 58.0% | 140 | 38 | 4 | 309 | 134 |
| 2014-12-31 | 421 | 248 | 58.9% | 132 | 41 | 3 | 301 | 131 |
| 2015-12-31 | 418 | 262 | 62.7% | 123 | 33 | 4 | 295 | 142 |
| 2016-12-31 | 416 | 276 | 66.3% | 112 | 28 | 4 | 276 | 138 |
| 2017-12-31 | 416 | 290 | 69.7% | 98 | 28 | 7 | 263 | 140 |
| 2018-12-31 | 410 | 310 | 75.6% | 78 | 22 | 7 | 242 | 144 |
| 2019-12-31 | 407 | 329 | 80.8% | 60 | 18 | 8 | 212 | 135 |
| 2020-12-31 | 407 | 333 | 81.8% | 58 | 16 | 10 | 200 | 127 |
| 2021-12-31 | 404 | 343 | 84.9% | 48 | 13 | 8 | 172 | 112 |
| 2022-12-31 | 403 | 351 | 87.1% | 42 | 10 | 8 | 145 | 94 |
| 2023-12-31 | 401 | 362 | 90.3% | 28 | 11 | 9 | 98 | 61 |
| 2024-12-31 | 400 | 371 | 92.8% | 20 | 9 | 10 | 65 | 38 |
| 2025-12-31 | 400 | 382 | 95.5% | 9 | 9 | 13 | 36 | 20 |

### 5.4 C1 = S&P 500 (M3) + S&P 400 (M2), from 2012-01-13
| As-of | Members | Priced | Share priced | No Yahoo data | Yahoo starts later | Priced but suspect recycled | Members that left the index later | of those priced |
|---|---|---|---|---|---|---|---|---|
| 2012-01-13 | 915 | 576 | 62.9% | 264 | 75 | 8 | 430 | 105 |
| 2012-12-31 | 912 | 584 | 64.0% | 259 | 69 | 7 | 419 | 103 |
| 2013-12-31 | 913 | 597 | 65.4% | 251 | 65 | 7 | 407 | 101 |
| 2014-12-31 | 913 | 606 | 66.4% | 241 | 66 | 6 | 395 | 98 |
| 2015-12-31 | 920 | 636 | 69.1% | 223 | 61 | 7 | 383 | 110 |
| 2016-12-31 | 922 | 669 | 72.6% | 204 | 49 | 7 | 361 | 117 |
| 2017-12-31 | 921 | 696 | 75.6% | 180 | 45 | 9 | 342 | 125 |
| 2018-12-31 | 915 | 727 | 79.5% | 150 | 38 | 9 | 316 | 135 |
| 2019-12-31 | 912 | 762 | 83.5% | 121 | 29 | 12 | 278 | 132 |
| 2020-12-31 | 912 | 777 | 85.2% | 108 | 27 | 14 | 256 | 125 |
| 2021-12-31 | 909 | 795 | 87.5% | 90 | 24 | 14 | 230 | 119 |
| 2022-12-31 | 906 | 819 | 90.4% | 67 | 20 | 16 | 187 | 104 |
| 2023-12-31 | 904 | 837 | 92.6% | 46 | 21 | 19 | 126 | 65 |
| 2024-12-31 | 903 | 854 | 94.6% | 32 | 17 | 22 | 88 | 45 |
| 2025-12-31 | 903 | 872 | 96.6% | 14 | 17 | 25 | 46 | 22 |

C1 with M5 for the S&P 500 part is in the manifest (`coverage.C1_M5+M2`).

### 5.5 Missing members by listing-status evidence (S&P 500 M3; S&P 400 M2)

"AV delisted" = Alpha Vantage lists the symbol as delisted; "M5 delisting event" = M5 event log marks the symbol retired. "No listing evidence" = neither source says anything: ticker changes, symbols that Yahoo does not know, or gaps in the lists. EDGAR Form 25 not used.

S&P 500 (M3):
| As-of | Missing without prices | AV+M5 delisting evidence | AV delisted only | M5 delisting event only | No listing evidence |
|---|---|---|---|---|---|
| 1996-01-02 | 304 | 17 | 80 | 7 | 200 |
| 1996-12-31 | 301 | 17 | 79 | 7 | 198 |
| 1997-12-31 | 281 | 17 | 78 | 7 | 179 |
| 1998-12-31 | 275 | 17 | 77 | 8 | 173 |
| 1999-12-31 | 264 | 19 | 75 | 8 | 162 |
| 2000-12-31 | 254 | 22 | 82 | 8 | 142 |
| 2001-12-31 | 251 | 24 | 85 | 9 | 133 |
| 2002-12-31 | 241 | 25 | 79 | 9 | 128 |
| 2003-12-31 | 237 | 25 | 77 | 10 | 125 |
| 2004-12-31 | 235 | 28 | 80 | 10 | 117 |
| 2005-12-31 | 225 | 29 | 82 | 10 | 104 |
| 2006-12-31 | 214 | 34 | 82 | 13 | 85 |
| 2007-12-31 | 197 | 34 | 87 | 13 | 63 |
| 2008-12-31 | 191 | 40 | 82 | 13 | 56 |
| 2009-12-31 | 178 | 44 | 77 | 12 | 45 |
| 2010-12-31 | 170 | 46 | 74 | 11 | 39 |
| 2011-12-31 | 160 | 45 | 70 | 10 | 35 |
| 2012-12-31 | 151 | 46 | 64 | 11 | 30 |
| 2013-12-31 | 145 | 48 | 59 | 8 | 30 |
| 2014-12-31 | 140 | 45 | 59 | 8 | 28 |
| 2015-12-31 | 128 | 42 | 50 | 8 | 28 |
| 2016-12-31 | 113 | 43 | 37 | 8 | 25 |
| 2017-12-31 | 99 | 42 | 25 | 8 | 24 |
| 2018-12-31 | 88 | 42 | 13 | 9 | 24 |
| 2019-12-31 | 72 | 36 | 11 | 10 | 15 |
| 2020-12-31 | 61 | 28 | 11 | 8 | 14 |
| 2021-12-31 | 53 | 20 | 11 | 8 | 14 |
| 2022-12-31 | 35 | 11 | 9 | 5 | 10 |
| 2023-12-31 | 28 | 9 | 9 | 3 | 7 |
| 2024-12-31 | 20 | 5 | 7 | 3 | 5 |
| 2025-12-31 | 13 | 2 | 6 | 0 | 5 |

S&P 400 (M2):
| As-of | Missing without prices | AV+M5 delisting evidence | AV delisted only | M5 delisting event only | No listing evidence |
|---|---|---|---|---|---|
| 2012-01-13 | 188 | 12 | 118 | 8 | 50 |
| 2012-12-31 | 186 | 13 | 118 | 8 | 47 |
| 2013-12-31 | 178 | 12 | 115 | 9 | 42 |
| 2014-12-31 | 173 | 14 | 116 | 8 | 35 |
| 2015-12-31 | 156 | 13 | 109 | 7 | 27 |
| 2016-12-31 | 140 | 12 | 96 | 6 | 26 |
| 2017-12-31 | 126 | 12 | 81 | 6 | 27 |
| 2018-12-31 | 100 | 11 | 65 | 3 | 21 |
| 2019-12-31 | 78 | 7 | 52 | 1 | 18 |
| 2020-12-31 | 74 | 7 | 52 | 0 | 15 |
| 2021-12-31 | 61 | 6 | 46 | 0 | 9 |
| 2022-12-31 | 52 | 7 | 36 | 0 | 9 |
| 2023-12-31 | 39 | 4 | 29 | 0 | 6 |
| 2024-12-31 | 29 | 4 | 20 | 0 | 5 |
| 2025-12-31 | 18 | 1 | 13 | 0 | 4 |

## 6. Source quality observations (not judged against any bar)

- M3 point-in-time count of S&P 500 members: 487 at 1996-01-02, 497 at 2005-12-31, 505 at 2017-12-31; M5: 376, 456, 502. M5 has fewer members than M3 in the early years; which one is closer to the true index was not checked.
- M2 back-rolled S&P 400 membership has 431 symbols at 2012-01-13 and 416 at 2017-12-31 against a nominal 400, because the table is "Selected" changes and ticker changes are not recorded. Treat S&P 400 membership before about 2020 as approximate.
- Ticker changes look like removals plus additions in M3 and M2, so some `no_data` members are still listed under a new ticker.

## 7. Remaining-bias caveat and ToS caveats

- **Remaining bias:** where a delisted member has no Yahoo prices it is absent from any snapshot built from this data; where a ticker is reused, a wrong series can be attached. The direction of the remaining bias is not assumed (`option-b/README.md` §5.1): missing acquired names and missing bankrupt names push results in opposite directions. The size of the bias is not measured by this probe.
- **Label** for C1 and for C2: "survivorship-reduced, not survivorship-free".
- **Yahoo ToS** (https://legal.yahoo.com/us/en/yahoo/terms/otos/index.html, accessed 2026-12-01 per README §9): §2(d)(9) prohibits automated collection without express permission and §2(d)(10) prohibits building a database/archive from the content. `yfinance` is an automated means; a snapshot is a database. Status stays `unclear - PO to confirm`, as in D-017 caveat (b). The committed `yahoo_status.json` holds only symbol, status, row count and first/last bar date, no prices.
- **GitHub reconstructions (M3, M5):** MIT-licensed files, but upstream rights to the underlying facts are unclear (M3 derives from a book and Wikipedia; M5 from Wikipedia). `unclear - PO to confirm`. Raw downloads are not committed.
- **Wikipedia (M2):** CC BY-SA 4.0; share-alike for derived membership tables inside a private repo is `unclear - PO to confirm`.
- **Alpha Vantage (M7):** personal, non-commercial use (https://www.alphavantage.co/terms_of_service/, accessed 2026-12-01); storage and redistribution not stated. Raw files are not committed.

## 8. Decisions needed from the PO (Gate 1) and open inputs

The PO decides (D-018): (1) C1 vs C2; (2) the coverage bar; (3) or fallback to (a). If (a), the issue ends here.
Open input if EDGAR Form 25 evidence (M6) is wanted: a declared User-Agent contact string for SEC fair access, supplied by the PO (e.g. via an env variable). Not needed for the numbers above.

## 9. Reproduce

```bash
cd research && uv sync
uv run python -m apexres.pit.run sources   # needs ALPHAVANTAGE_API_KEY in repo-root .env for M7
uv run python -m apexres.pit.run yahoo     # ~1 h, resumable
uv run python -m apexres.pit.run report    # writes probe/a06l/manifest.json, yahoo_status.json
```
Yahoo results change over time; the manifest records the access time and yfinance version.
