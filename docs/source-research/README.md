# Source research — A0.1 Extract source rules

**Task:** A0.1 (issue #2), extended by A0.1c (issue #7: YouTube captions and public script pages) and A0.1d (issue #12: PO spot-check applied, §2.1). **Type:** research. **Prepared:** 2026-11-30.

This pack records what the 4PS sources actually say. It upgrades no rule status, sets no
thresholds and closes no decision. Statuses here are **proposals** for the Product Owner
(`00-MASTER-SPEC.md` §0.1). Decisions are cited by their `00` §17 IDs (D-001…D-016) only.

| File | Content |
|---|---|
| `README.md` | Source index, access log, method, PO questions |
| `claims.md` | Claim table (SC-xxx), topic coverage, M-001…M-016 registry check, `01` §6 parameter check |
| `discrepancies.md` | Source-vs-source and source-vs-spec differences |
| `leads.md` | A0.1c: verdict for each unverified lead L1–L23 (issue #7) |
| `sources/video-notes-po.md` | PO notes on V1/V2, copied verbatim from issue #3 |

## 1. Source index

Access date for every row: **2026-11-30**.

| ID | Title | URL / repo path | Type | Access result | How accessed / reason |
|---|---|---|---|---|---|
| SRC-01 | V1 — Sublime Trading, "This 2-Step Process Finds Stocks That Climb 80%+" (published 2025-06-26) | https://www.youtube.com/watch?v=z_C6g7Rncdk | video-notes | PARTIAL | Content accessed **only via the PO notes file SRC-03**. The video was not watched. HTTP fetch of the YouTube page returned metadata only (title and publish date match the notes), behind a consent page; no transcript or captions were retrieved. No timecodes exist. *A0.1c: captions were later retrieved as SRC-12.* |
| SRC-02 | V2 — Sublime Trading, "This 2-Step Process Finds Stocks That Climb 80%+" (published 2024-07-26) | https://www.youtube.com/watch?v=sYS9NHEi_Ok&list=PLjrCxtESqNv-ds3mcdCrW6QZwTkCV56OZ | video-notes | PARTIAL | Same as SRC-01: content accessed only via SRC-03; video not watched; page metadata only; no transcript; no timecodes. *A0.1c: captions were later retrieved as SRC-13.* |
| SRC-03 | PO notes on V1 and V2 (PO-confirmed summary, not a verbatim transcript) | `docs/source-research/sources/video-notes-po.md` (copy of https://github.com/vadimvvlasov/apex-investment-hub-app/issues/3#issuecomment-7269784511) | video-notes | REACHED | Fetched with `gh api …/issues/comments/7269784511`; copied verbatim. `00` §0.3 level 1. Locators: `V1 §bullet N`, `V2 §bullet N`, `V1 §summary`, `V2 §summary`, `§differences`. |
| SRC-04 | The Ultimate Stock Market Blueprint (complete, 2 pages, per PO) | `docs/The Stock Market Blueprint.pdf` | pdf | REACHED | Text extracted with `pdftotext -layout`. Page 1: title, introduction, list of three steps. Page 2: Step 1–3 detail. Images (if any) not analysed. |
| SRC-05 | Zaheer Anwari, "The Risk Management Rules Behind My 30% Annual Stock Market Returns" (Substack, 2025-10-13) | https://sublimetrading.substack.com/p/the-risk-management-rules-behind | article | REACHED | HTTP GET, HTML converted to text. Full article text available without login. Chart screenshots not analysed (text only). |
| SRC-06 | Zaheer Anwari, "How I Turn 80% Stock Gains Into Long-Term Wealth" (Substack, 2025-09-24) | https://sublimetrading.substack.com/p/how-i-turn-80-stock-gains-into-long | article | REACHED | As SRC-05. Chart screenshots not analysed. |
| SRC-07 | Zaheer Anwari, "I Find Stocks That Climb Over 80% In 12 Months Using A Little-Known Chart Pattern" (Substack, 2025-08-03) | https://sublimetrading.substack.com/p/i-find-stocks-that-climb-over-80 | article | REACHED | As SRC-05. Chart screenshots not analysed. |
| SRC-08 | Sublime Trading, "How To Buy Stocks In 5 Simple Steps" (sublimetrading.io blog, published 2022-01-28) | https://sublimetrading.io/how-to-buy-stocks-in-5-simple-steps/ | article | REACHED | HTTP GET, HTML converted to text. Full text. Images and the referenced "9 Questions" broker PDF not analysed. |
| SRC-09 | Zaheer Anwari, LinkedIn post "Cocoa is back on the radar…" (4PS sequence and phase reset) | https://www.linkedin.com/posts/zaheeranwari_cocoa-is-back-on-the-radar-broken-out-from-activity-7275843338732277760-Hxtt | post | REACHED | HTTP GET without login; full post text returned. Some comments are behind the login wall (not needed). Chart image not analysed. |
| SRC-10 | sublimetrading.io — "Frequently Asked Questions" section | https://sublimetrading.io/ (FAQ section of the home page) | web page | REACHED | `https://sublimetrading.io/faq/`, `/faqs/`, `/faq-2/`, `/frequently-asked-questions/` all returned HTTP 404. The FAQ is a section of the home page; fetched there by HTTP GET. |
| SRC-11 | Paid / login-only author materials (courses, members area, paid scanner, "9 Questions" PDF, compound calculator) | e.g. `members.sublimetrading.io`, `community.sublimetrading.io` | web page | UNREACHABLE | Out of scope by PO decision (issue #2, PO answers §4): paid or login-only. Not attempted. |

**A0.1c additions (issue #7).** Access date for every row below: **2026-11-30**. Video rows: captions
retrieved with the §2 command; language `en-orig`; kind `auto` (YouTube machine captions; no manual English
captions exist for any of these videos). The sha256 is of the local `.vtt` file, which is not committed.
Video selection and target gaps: §1a.

| ID | Title | URL / repo path | Type | Access result | How accessed / reason |
|---|---|---|---|---|---|
| SRC-12 | V1 captions — "This 2-Step Process Finds Stocks That Climb 80%+" (2025-06-26) | https://www.youtube.com/watch?v=z_C6g7Rncdk | video captions | REACHED | Captions only. sha256 `1bb65dec87d337d24d0ff75678d6cb3787806e854f9b677c3305a53ecfb4f0e7`. Level 2 beside SRC-03 (PO answer Q1); never overwrites SRC-03. |
| SRC-13 | V2 captions — "This 2-Step Process Finds Stocks That Climb 80%+" (2024-07-26) | https://www.youtube.com/watch?v=sYS9NHEi_Ok | video captions | REACHED | Captions only. sha256 `8ac17c4ca57e8c0027f6a4e72b01c04aeba9b077b5b7a90ff686f7120902347e`. Level 2 beside SRC-03. |
| SRC-14 | Interview with Zaheer Anwari (2023-10-03), uploaded by the third-party channel "Karen Newton - Business and Wealth Strategy" | https://www.youtube.com/watch?v=VAjOXTfIxgo | video captions | REACHED | Captions only. sha256 `963c2b20ffe6c73a759e3445059a912a84c302dab00ba56ab3870c2b144ba4e0`. Not on the author's channel: claims from it are capped at SOURCE-PARTIAL until the PO classifies it (§3 Q16). The host's lines are not the author's and are not cited. |
| SRC-15 | "My Full Guide To Finding Top Stocks In 2025" (2025-01-14) | https://www.youtube.com/watch?v=-K7Cwl0TmH8 | video captions | REACHED | Captions only. sha256 `829e2f597a8922f1bd39ae15cd1fed5d1216a3d02adbada89a5b47dd600adc83`. |
| SRC-16 | "How I Scan 1,000s of Stocks to Find 3–5 Winners (Weekly Routine)" (2026-05-14) | https://www.youtube.com/watch?v=JqVn43p9Ce4 | video captions | REACHED | Captions only. sha256 `d63a2d76354b751cfc5a0c204ef5bb9975db65fb6dee4d980c7ba5ede383cce9`. |
| SRC-17 | "I Generate 30% Profit Per Year In The Stock Market — Here's My System" (2026-07-01) | https://www.youtube.com/watch?v=U4CxpfBa9MU | video captions | REACHED | Captions only. sha256 `97f4396646790533ee9d25af1ab18047c08e8e1a3b28e3f43906acbbb438af08`. |
| SRC-18 | "Mentoring Mondays - Stoploss" (2019-04-15) | https://www.youtube.com/watch?v=iSleEChjSpE | video captions | REACHED | Captions only. sha256 `261d1180b573aa5d3b918c7321f512334a83611c9ccc6d2811c41c308ac6b897` (re-downloaded once on 2026-11-30; same hash). Forex-era episode. |
| SRC-19 | "How I Found the Most Profitable Stocks After Analyzing 50,000!" (2025-03-11) | https://www.youtube.com/watch?v=qjRBpDp1BXI | video captions | REACHED | Captions only. sha256 `a460b52b551dd224739b276547912353614ed5cceb05094cc41833d927ea38f1`. |
| SRC-20 | "How To Protect Your Stocks Portfolio In A Market Correction" (2025-03-21) | https://www.youtube.com/watch?v=IPBl9eQQ-H8 | video captions | REACHED | Captions only. sha256 `b9c47a6980f21bb289e5c8ae1679e9d8786bef7683f7bd420d6d23544ccbdd30`. |
| SRC-21 | "How We Invest With Multiple Timeframes" (2021-05-23) | https://www.youtube.com/watch?v=BPoz5GzB6oM | video captions | REACHED | Captions only. sha256 `a6e7e7b69acd682f572f0833b76c2b4be4e8055d5331ac0ca5b1f8e14ae9730d`. |
| SRC-22 | "My Investing Routine" (2022-07-01) | https://www.youtube.com/watch?v=2zKnLWziOHk | video captions | REACHED | Captions only. sha256 `6105f02ca53d09f607331fff898e4460c039cd8358eaa05aec096bbb5dff367d`. Covers stocks, commodities and currencies together. |
| SRC-23 | "Trade Management System - Mentoring Mondays Analysis" (2019-04-22) | https://www.youtube.com/watch?v=08DPmTlySjk | video captions | REACHED | Captions only. sha256 `05c65e1b983f6eebfedfd86aad06fb06a707405b66005fea4ec64d5646c9d252`. Only 00:00–05:27 is the author; the rest is a co-presenter's forex/stock market update and is not cited. |
| SRC-24 | "I Found The Fastest Way To Spot Stocks That Climb 80%" (2025-03-04) | https://www.youtube.com/watch?v=TypA0_FrZYA | video captions | REACHED | Captions only. sha256 `cee674e288955e957941eafabc3a53e996b0fba636148d9f09431178cbbb95f3`. |
| SRC-25 | "I Would Stop Investing In Stocks If This Happens" (2025-04-15) | https://www.youtube.com/watch?v=2B0iJ2tlz94 | video captions | REACHED | Captions only. sha256 `9da04cfa493a72bf875f3aa27c84892cda7466d59a686851b16ac8d0840ec878`. |
| SRC-26 | TradingView script "Sublime Trading \| Donchian Breakout Signals" by user `Sublime_Trading` (published 2023-08-03, protected source) | https://www.tradingview.com/script/H9oxTSkY-Sublime-Trading-Donchian-Breakout-Signals/ | web page | REACHED — **attribution unconfirmed** | HTTP GET without login; description text read in full (code is protected, not visible). Locators: description headings. Attribution: neither sublimetrading.io nor any reviewed video description links this script; the TradingView profile links `x.com/sublime_trading`, the handle sublimetrading.io also links. Under the issue #7 attribution rule it gets no SOURCE-CONFIRMED proposal (§3 Q17). |
| SRC-27 | TradingView script "Sublime Trading \| Trend Strength Filter" by user `Sublime_Trading` (published 2023-08-03, protected source) | https://www.tradingview.com/script/SOf51rWw-Sublime-Trading-Trend-Strength-Filter/ | web page | REACHED — **attribution unconfirmed** | As SRC-26. |
| SRC-28 | TradingView script "PoC" by user `Sublime_Trading` (published 2018-08-17, invite-only) | https://www.tradingview.com/script/OmKkMNDK-PoC/ | web page | PARTIAL — **attribution unconfirmed** | HTTP GET; only the short public description is visible. The script is invite-only (access through the author), so its logic is out of scope (paid / gated, like SRC-11). |
| SRC-29 | LinkedIn post `jonulin_home-activity-7480812043642773504` (named in lead L1) | https://www.linkedin.com/posts/jonulin_home-activity-7480812043642773504 | post | UNREACHABLE | HTTP GET without login returned HTTP 404 (2026-11-30). Per PO answer Q4 it is a third-party post and a lead only; it yields no claims. |
| SRC-30 | PO strategy spec v2, "Sublime Trading — спецификация стратегии" (Russian, rules R0–R35; PO-confirmed summary, level 1, `00` §0.3; a PO proposal, not an accepted decision) | `docs/source-research/sources/po-strategy-spec-v2.md` (committed in a40596a) | spec (PO document) | REACHED | Author: PO (spec v2, dated 2026-12-09); per PO G1 answer on issue #34, video references inside it are PO-verified. Access date: **2026-12-09** (differs from the 2026-11-30 default above). sha256 `88200600ba15b8fcf1dddd6d5c980289ec3b65b314c72ae205830ae93c396528`. Timestamps are quoted as given and not cross-checked: Whisper transcripts (`research/data/transcripts/`, local-only) are absent. Mapping to the registry: `spec-v2-mapping.md` (A0.8, issue #34). |

Not used as a source: the V1 Lovable app `../apex-investment-hub/` (code and mock data), the
spec drafter's summaries in `00`/`01`, and anything else not listed above.

## 1a. A0.1c video selection (issue #7)

Fixed before caption extraction started. Cap (PO answer Q3, issue #7): 4 mandatory + up to 10 extra.
Candidates came from `yt-dlp --flat-playlist` on `https://www.youtube.com/@SublimeTrading/videos`
(411 entries, 2026-11-30). Extra videos were picked only where the title, description or chapter list
matches an open A0.1 gap or lead. No whole-channel sweep. Metadata (title, publish date, availability,
caption kind) is from `yt-dlp --dump-json --skip-download`, 2026-11-30.
"auto" = YouTube machine captions; no video in this list has manual (channel-uploaded) English captions.

| SRC | Video ID | URL | Title (per metadata) | Published | Availability | Captions | Target gap / DX / lead |
|---|---|---|---|---|---|---|---|
| SRC-12 | `z_C6g7Rncdk` | https://www.youtube.com/watch?v=z_C6g7Rncdk | This 2-Step Process Finds Stocks That Climb 80%+ (V1) | 2025-06-26 | public | auto | Mandatory. V1 vs SRC-03 notes; DX-08, DX-09, DX-11; L7, L14 |
| SRC-13 | `sYS9NHEi_Ok` | https://www.youtube.com/watch?v=sYS9NHEi_Ok | This 2-Step Process Finds Stocks That Climb 80%+ (V2) | 2024-07-26 | public | auto | Mandatory. V2 vs SRC-03 notes; DX-08, DX-09, DX-14; L7, L14 |
| SRC-14 | `VAjOXTfIxgo` | https://www.youtube.com/watch?v=VAjOXTfIxgo | Zaheer Anwari Sublime Trading | 2023-10-03 | public | auto | Mandatory (named in L2, L7, L12). **Uploaded by a third-party channel** ("Karen Newton - Business and Wealth Strategy"), an interview with the author; see §2 |
| SRC-15 | `-K7Cwl0TmH8` | https://www.youtube.com/watch?v=-K7Cwl0TmH8 | My Full Guide To Finding Top Stocks In 2025 | 2025-01-14 | public | auto | Mandatory. Chapters "Scanner Program", "Risk Allocation": funnel counts (DX-08), scanner filters (DX-09); L7, L8, L10, L14 |
| SRC-16 | `JqVn43p9Ce4` | https://www.youtube.com/watch?v=JqVn43p9Ce4 | How I Scan 1,000s of Stocks to Find 3–5 Winners (Weekly Routine) | 2026-05-14 | public | auto | Funnel counts (DX-08), scanner volume / history filters; L7, L8, L14, L20 |
| SRC-17 | `U4CxpfBa9MU` | https://www.youtube.com/watch?v=U4CxpfBa9MU | I Generate 30% Profit Per Year In The Stock Market — Here's My System | 2026-07-01 | public | auto | Whole-system walk-through: ATR period/multiplier (DX-01), risk caps (DX-04), add-ons (DX-10), holding period (DX-18); L4, L10, L11, L16, L19 |
| SRC-18 | `iSleEChjSpE` | https://www.youtube.com/watch?v=iSleEChjSpE | Mentoring Mondays - Stoploss | 2019-04-15 | public | auto | Chapters "The Formula", "Moving Averages": ATR period/multiplier (DX-01), SMA exit (DX-02); L4, L16 |
| SRC-19 | `qjRBpDp1BXI` | https://www.youtube.com/watch?v=qjRBpDp1BXI | How I Found the Most Profitable Stocks After Analyzing 50,000! | 2025-03-11 | public | auto | Chapters "Identifying breakout stocks", "Developing an exit strategy", "Managing risk with stops": breakout definition (D-003), SMA50 exit (DX-02), Phase 1/2 durations; L6, L9, L18 |
| SRC-20 | `IPBl9eQQ-H8` | https://www.youtube.com/watch?v=IPBl9eQQ-H8 | How To Protect Your Stocks Portfolio In A Market Correction | 2025-03-21 | public | auto | Market top / trailing stops hit, rebalance, breadth, regime (DX-06); L12, L15, L17, L23 |
| SRC-21 | `BPoz5GzB6oM` | https://www.youtube.com/watch?v=BPoz5GzB6oM | How We Invest With Multiple Timeframes | 2021-05-23 | public | auto | Chapters "Monthly Time Frame", "The Logic behind the 200 Simple Moving Average": SMA periods per timeframe; L2, L3, L20 |
| SRC-22 | `2zKnLWziOHk` | https://www.youtube.com/watch?v=2zKnLWziOHk | My Investing Routine | 2022-07-01 | public | auto | Chapters "Scanning Criteria", "History of Performance": scanner filters (DX-09), Phase 1 history length; L8, L9 |
| SRC-23 | `08DPmTlySjk` | https://www.youtube.com/watch?v=08DPmTlySjk | Trade Management System - Mentoring Mondays Analysis | 2019-04-22 | public | auto | Chapter "Mastering trade management": trailing stop / exit hierarchy (DX-02), add-ons (DX-10); L11, L16 |
| SRC-24 | `TypA0_FrZYA` | https://www.youtube.com/watch?v=TypA0_FrZYA | I Found The Fastest Way To Spot Stocks That Climb 80% | 2025-03-04 | public | auto | 4PS phase identification: Phase 1/2 durations (DX-16, D-001, D-002); L9 |
| SRC-25 | `2B0iJ2tlz94` | https://www.youtube.com/watch?v=2B0iJ2tlz94 | I Would Stop Investing In Stocks If This Happens | 2025-04-15 | public | auto | Market regime / stand-aside condition (DX-06, D-012), S&P 500 barometer, breadth; L15, L17 |

Public non-YouTube pages checked for leads only (PO answer Q4): listed as SRC-26+ in §1 when used.

## 2. Method and evidence rules applied

- PDF: `pdftotext -layout`. Web pages: plain HTTP GET, HTML converted to text, read in full.
  Only text was read. Charts and screenshots in the articles were not analysed.
- Video content comes only from SRC-03 (PO notes). Nothing about the videos goes beyond the notes.
  No video claim has a timestamp; none exist.
  *(A0.1 baseline. Superseded by §2.1 for SRC-12 and later: caption claims carry `mm:ss`.)*
- Quotes from third-party material are 25 words or fewer.
- Each numeric value in `claims.md` carries its source locator and a `rule` / `example` flag.
  Values that differ between sources are listed separately in `discrepancies.md`, not merged.
- `SOURCE-CONFIRMED` is proposed only when the locator points to a `REACHED` source (SRC-03…SRC-10).
  Video claims cite SRC-03 (the reached notes file), with locator `V1/V2 §bullet N`.
  *(A0.1 baseline. Superseded by §2.1 for SRC-12 and later, which sets its own status caps.)*
- The status column is a proposal. `01` §2 and `00` §3.3 are unchanged.

### 2.1 A0.1c method (issue #7): video captions and public script pages

**Caption source level (PO answer Q1, issue #7, option b), as applied here:**
- Captions of the author's own videos are `00` §0.3 **level 2** (official author material).
- A qualitative rule may be proposed `SOURCE-CONFIRMED` when the caption text is unambiguous.
- Every **number** taken from captions is marked `caption-unverified` and stays `SOURCE-PARTIAL` until the PO
  spot-checks it at the cited `mm:ss` (PO answer Q5). Spot-check verdicts come as a PR comment at G2 and feed #5;
  statuses are not changed in this PR. *(A0.1d: the verdict came on issue #7; applied per locator, see "PO spot-check
  (Q5) result" below.)*
- V1/V2 captions (SRC-12/SRC-13) are level 2 beside the PO notes SRC-03 (level 1). They never overwrite SRC-03;
  differences are DX rows. A caption segment becomes level 1 only after the PO confirms that segment.
- SRC-14 is an interview uploaded by a third-party channel. Q1 covers "the official channel", so claims from SRC-14
  are capped at `SOURCE-PARTIAL` until the PO decides (§3 Q16).
- Claims say "per captions"; nothing here says what a video "shows". On-screen charts and frames were not analysed.

**PO spot-check (Q5) result (A0.1d, issue #12).** Authoritative input: PO verdict on issue #7,
https://github.com/vadimvvlasov/apex-investment-hub-app/issues/7#issuecomment-7275911345 (2026-11-30): all 15 items
OK (item 14 split into 14a = V1 and 14b = V2, so 16 locators). It supersedes the PR #8 comment "PO spot-check (Q5) —
not performed at G2". The PR #8 LLM reply is not evidence. Verified locators (exactly these):

| Item | Locator | Claim | Item | Locator | Claim |
|---|---|---|---|---|---|
| 1 | SRC-15 07:40 | SC-071 | 9 | SRC-14 04:48 | SC-061 |
| 2 | SRC-17 20:47 | SC-083 | 10 | SRC-14 06:02 | SC-061 |
| 3 | SRC-24 05:40 | SC-078 | 11 | SRC-14 07:15 | SC-058 |
| 4 | SRC-24 05:45 | SC-078 | 12 | SRC-16 08:06 | SC-075 |
| 5 | SRC-19 03:01 | SC-079 | 13 | SRC-22 10:05 | SC-069 |
| 6 | SRC-15 05:13 | SC-068 | 14a | SRC-12 05:24 | SC-051 |
| 7 | SRC-15 05:20 | SC-068 | 14b | SRC-13 02:46 | SC-053 |
| 8 | SRC-15 07:59 | SC-072 | 15 | SRC-17 24:41 | SC-086 |

- **`PO-spot-checked (Q5)`** replaces `caption-unverified` for a number at one of these 16 locators. It means the PO
  heard the spoken words at that `mm:ss` and they match the caption. The marker is applied **per locator**, not per
  claim: other quotes in the same row keep `caption-unverified`.
- **Second round (`PO-spot-checked (Q5-r2, audio)`).** PO answer 5 on issue #12,
  https://github.com/vadimvvlasov/apex-investment-hub-app/issues/12#issuecomment-7277349696 (2026-11-30), prepared from
  the PO's local video copies and posted on the PO's behalf: method (a) audio, Whisper `small.en` ASR on the local
  audio track (independent of YouTube ASR). It confirms SRC-17 19:11 (SC-081; spoken 19:09–19:19), 20:04 (SC-082;
  20:05–20:24), 21:13 and 22:03 (SC-083; spoken 21:13 / 22:06) and 24:07 (SC-084; 23:58–24:13). Per PO answer 4, SRC-17
  18:51 (audio, "the daily charts") and chart frames at 19:15 / 20:50 ("1D") make the SC-083 timeframe **Daily
  (source-stated)**; this is not evidence for Q17 or DX-19. The second-round marker is kept distinct from the 15-item
  check above.
- **Every other caption number stays `caption-unverified`.** Explicitly not checked: SRC-15 07:53 ("greater than four",
  SC-071; the local copy has no audio) and "1 million" at SRC-12 05:34 / SRC-13 02:48 (SC-051, SC-053).
- The SRC-12 05:24 and SRC-13 02:46 segments are PO-confirmed and become `00` §0.3 **level 1** (rule above); SRC-03
  is unchanged.
- Status effects (proposals only, `claims.md` §1): SC-072, SC-075 and SC-079 are proposed SOURCE-CONFIRMED; every other
  re-marked row stays SOURCE-PARTIAL with its remaining reason. The SRC-14 cap (Q16) and the attribution cap (Q17) still
  apply. Readings of SC-068 / SC-078 / SC-079 follow PO answers 1–3 on issue #12 (source readings, not D-001 / D-002
  values). No M-xxx or D-xxx status changes; no DX row or PO question is closed here.

**Caption retrieval (captions only, no media).** Run once per video ID, 2026-11-30, `yt-dlp` 2026.03.17,
in a scratch directory outside the repo:

```bash
yt-dlp --no-update --skip-download --write-auto-subs --write-subs \
  --sub-langs en-orig --sub-format vtt -o "%(id)s.%(ext)s" -- <VIDEO_ID>
sha256sum -- <VIDEO_ID>.en-orig.vtt
```

Metadata (title, publish date, availability, caption kinds) came from
`yt-dlp --no-update --skip-download --dump-json -- <VIDEO_ID>`; candidate titles from
`yt-dlp --flat-playlist --print "%(id)s|%(title)s|%(duration)s" https://www.youtube.com/@SublimeTrading/videos`.
`--write-subs` was passed so manual captions would have been preferred; none exist, so every file is `auto`.
No `.vtt` or other caption, transcript, video or audio file is committed.

**Locators.** `SRC-xx mm:ss` is the start time of the caption line where the quote begins, read from the `.vtt`
cue timings. Quotes copy the machine caption text as is, including recognition errors
(e.g. "donen 20" = Donchian 20, "training stop losses" = trailing stop losses). The meaning given in the
paraphrase column is the reading of such errors; QA can check it at the `mm:ss`.

**`caption-unverified`** marks any number taken from captions: homophone risk (15/50, 13/30, 14/40), numbers
without units, and ranges. SMA periods that match a reached text source (SRC-06) are still marked.
A0.1d: numbers at PO-verified locators carry `PO-spot-checked (Q5)` or `PO-spot-checked (Q5-r2, audio)` instead
("PO spot-check (Q5) result" above).

**Public script pages (PO answer Q4).** TradingView pages were fetched by HTTP GET without login; only the
public description text was read. Attribution rule (issue #7 constraints): a page counts as the author's only if
the author's channel, sublimetrading.io or a verified author profile links it or names it as the author's.
SRC-26…SRC-28 are published under the TradingView user `Sublime_Trading`, but no such link was found, so they are
recorded as `attribution unconfirmed`. Their claims are capped at `SOURCE-PARTIAL`.

**Leads L1–L23** (issue #7 PO comments) were used only as a checklist. `leads.md` gives a verdict per lead from
primary sources. The LLM summaries are never cited.

## 3. PO questions raised by this research

Numbers below carry their source inline as `[SRC-xx locator, flag; SC-xxx]`. A number from the spec
is marked `[spec, not a source]`. No value is proposed here; threshold selection belongs to #5 (A0.6).

1. **ATR stop period (D-008, M-012).** SRC-08 uses ATR over 5 days "just as an example", with multipliers 2–4 `[SRC-08 "A Well Placed Initial Stoploss", example; SC-024]`. SRC-06 uses ATR over 7 days × 4 `[SRC-06 "Cut Losers Short", example; SC-025]`. Which source-referenced example(s) should the review preset cite? (DX-01)
   - *A0.1c update:* more variants found, not merged: ATR 15 × 4 `[SRC-26 "How is the stoploss price produced?", rule, attribution unconfirmed; SC-102]`, "at least a 4X multiplier" with no period `[SRC-15 07:40, rule, PO-spot-checked (Q5); SC-071]`, and the daily timeframe `[SRC-18 03:26, rule; SC-087]`. See DX-19 and Q17.
   - *A0.1d annotation:* SRC-15 07:40 ("4X") confirmed by the PO (item 1); 07:53 ("greater than four") not checked. Question unchanged.
2. **Daily SMA50 exit (M-013, D-009).** No reached source states a Daily SMA50 breach exit. SRC-08 mentions an SMA stop without a period in the text, and SRC-06 says the 20sma helps time exits `[SRC-06 "Where I Enter…", example; SC-027]`. Is there a source for M-013 as written? Otherwise, should its status be reviewed? (DX-02)
   - *A0.1c update:* still no Daily SMA50 breach exit in the 14 videos. The 50 SMA is described as support/resistance `[SRC-21 08:19, rule, caption-unverified; SC-092]`; only a 100 SMA is named, as someone else's alternative `[SRC-18 05:24, example, caption-unverified; SC-088]`. A Donchian 20 low stop appears instead (Q12).
3. **Sideways market = stand aside (D-012).** SRC-04 Step 1 and SRC-08 Step 3 say to stand aside from stocks in a sideways S&P 500. `00` §4.1 treats a sideways no-entry rule as APEX-PROPOSAL. Should it be recorded as source-based? No reached source defines how bull/bear/sideways is classified. Is a method expected from the PO, or is it an Apex decision? (DX-06)
   - *A0.1c update:* candidate classification methods now have locators: 200 SMA above/below `[SRC-21 08:12, SRC-14 18:38, rule, caption-unverified; SC-063]`, weekly 200 SMA break `[SRC-20 07:29; SC-063]`, breadth of assets above/below the 200 SMA `[SRC-22 08:29, rule; SC-064]`, a three-timeframe S&P check `[SRC-25 03:34; SC-065]`. See DX-27 and Q18.
4. **Short side (D-013, M-016).** SRC-04 Step 1 and SRC-08 say the author shorts the weakest stocks in a bear market, and V2 §bullet 7 mentions bear alignment. `00` §2.3 says shorts are not part of the original 4PS. Separately, `00` §3.3 rates mirrored short rules AMBIGUOUS / APEX-EXTENSION, while `01` M-016 rates them SOURCE-PARTIAL. Which framing and which status should the spec use? Does short stay out of MVP? (DX-05)
   - *A0.1c update:* more caption evidence that the author shorts in bear markets `[SRC-14 08:56, SRC-20 07:43, SRC-25 03:52, rule; SC-057, SC-066]`. See DX-30.
5. **Risk caps (D-010, D-011, M-014).** The sources give several limits that are not the same thing (DX-04):
   - risk per position 0.5%–2%, per day 2%–6%, max risk allocation 10%–20% `[SRC-05 "My Risk Management Framework", rule; SC-033]`;
   - a 1% risk allocation per leg, and never more than 1% per stock across legs `[SRC-05 "How I Average Over 30%/Year…", rule; SC-035]`;
   - typically 1%–2% `[SRC-06 "Cut Losers Short", example; SC-036]`;
   - typically 2% or less `[SRC-07 "Part 2", rule; SC-037]` and `[SRC-10 FAQ "How risky is investing?", rule; SC-039]`;
   - never more than 2% per investment and 20% across all investments `[SRC-08 "Step 4 › Risk Management", rule; SC-038]`.

   Which of these map to `risk_per_leg_pct`, `max_campaign_risk_pct` and `max_portfolio_open_risk_pct`?
   - *A0.1c update:* captions repeat 2% per position and 20% total exposure `[SRC-15 07:59, rule, PO-spot-checked (Q5); SC-072]` and 2% per trade `[SRC-18 00:21, SRC-23 01:43; SC-089]`. No new cap values.
   - *A0.1d annotation:* SRC-15 07:59 confirmed (item 8); SC-072 proposed SOURCE-CONFIRMED (same values as SC-038). The mapping question stays open.
6. **Phase 4 confirmation event (D-004, D-003).** SRC-06 says a daily bull flag confirms the breakout and calls the bull flag "Phase 3". Entry is above the high of the breakout bar that confirmed the bull flag. Is the confirmed bull flag the Phase 4 confirmation event, or a separate entry setup after it? (SC-010, SC-021)
   - *A0.1c update:* captions add a new all-time-high requirement for the Phase 3 → 4 move `[SRC-16 05:40, rule; SC-067]` and "wait for the second or the third breakout signal" `[SRC-17 19:11, rule, PO-spot-checked (Q5-r2, audio); SC-081]`. Question unchanged.
7. **Add-on trigger (D-010, M-015).** SRC-05 triggers a new leg with a 1% risk allocation on a breakout above the previous leg's 1:1 risk-to-reward target level `[SRC-05 "How I Average Over 30%/Year…", rule; SC-030]`. SRC-06 uses subsequent bull flags in Phase 4. Is one canonical, or are both allowed? (DX-10)
   - *A0.1c update:* "once a stock moves say one to one risk to reward in your favor buy more" `[SRC-15 08:20, rule, caption-unverified; SC-073]` agrees with the SRC-05 trigger.
8. **Scanner / universe filters: no canonical D-xxx covers this.** `00` §17 D-014 covers *fundamental* filters only, and no other `00` §17 ID covers technical scanner/universe filters.
   - V1 lists ~20,000 stocks → 50–200 candidates, with "volume > 1M" and "close above 200-day MA" `[SRC-03 V1 §bullet 4, rule (filters) / example (counts); SC-044]`.
   - V2 lists ~20,000 → 200–300, with "volume ~1M" and "above 200-day MA" `[SRC-03 V2 §bullet 4, rule (filters) / example (counts); SC-045]`.
   - SRC-08 lists new all-time highs and volume over 1 million `[SRC-08 "Step 2", rule; SC-046]`.

   (a) Should Apex's universe profile reproduce these filters? If so, which wording is canonical? (b) Should the technical scanner/universe filters go under an existing decision (for example a wider D-014), or under a new decision ID that the PO assigns? (DX-08, DX-09)
   - *A0.1c update:* V1/V2 captions use the same MA wording, "above the 200 day moving average closing price" `[SRC-12 05:24, SRC-13 02:46, rule, PO-spot-checked (Q5); SC-051, SC-053]` (DX-24). New filter candidates: at least 10 years of history `[SRC-15 05:13, rule, PO-spot-checked (Q5); SC-068]`, 11-sector scan `[SRC-14 03:49; SC-060]`, earnings blackout (Q15). Funnel counts vary widely (DX-21).
   - *A0.1d annotation:* items 6, 7, 14a, 14b confirmed. PO answer 3 (issue #12): "at least 10 years of History" is a scan / universe filter (data-availability precondition, `00` §4.2), cross-referenced to D-001 only. "1 million" at SRC-12 05:34 / SRC-13 02:48 stays caption-unverified. (a) and (b) stay open.
9. **Monthly "position vs prior-year high" (V1 §bullet 9).** It appears only in V1. Is it a required Monthly check or context only? (DX-11)
   - *A0.1c update:* no longer V1-only: price above last year's high = bullish bias, below last year's low = bearish, inside = stand aside `[SRC-21 07:03 / 07:09, rule; SC-091]`; same check in SRC-22 12:10 ("pyhl") and SRC-15 05:58. See DX-26.
10. **Strong vs weak breakout (D-003).** SRC-06 says a strong breakout closes "near the high of the day". Should this be a breakout-quality criterion? The source gives no threshold. (SC-020)
   - *A0.1c update:* captions repeat it: "the candle is bullish and closes near the high of its range" `[SRC-16 05:22, rule; SC-076]`. Still no threshold.
11. **Image content.** Charts and screenshots in SRC-05…SRC-09 were not analysed. Should a follow-up review them (for example the SMA stop period in SRC-08)?
   - *A0.1c update:* still open. A0.1c read caption text only; on-screen charts were not analysed (issue #7 out of scope).

### 3.1 New questions from A0.1c (issue #7)

12. **Donchian 20 low stop (D-008, D-009, M-011).** The 2026 system video puts the initial stop at the Donchian 20 low and trails it, exiting on the second break `[SRC-17 20:47, rule, PO-spot-checked (Q5); SRC-17 24:07, rule, PO-spot-checked (Q5-r2, audio); SC-083, SC-084]`. Older videos use ATR for all stops `[SRC-23 03:59, rule; SC-087]`. Should Apex support a Donchian stop model, or is this out of scope? (DX-20)
   - *A0.1d annotation:* 20:47 confirmed (item 2); 21:13 / 22:03 / 24:07 confirmed by audio (second round); SC-083 timeframe = Daily (source-stated, SRC-17 18:51). Question unchanged.
13. **Phase 1 history and Phase 2 minimum (D-001, D-002).** Captions give "a history of strong Trends over 5 to 10 years" and "typically 3 to 6 months as a minimum" `[SRC-24 05:40 / 05:45, rule, PO-spot-checked (Q5); SC-078]`, "at least 3 months" `[SRC-19 03:01, rule, PO-spot-checked (Q5); SC-079]` and "at least 10 years of History" as a scan filter `[SRC-15 05:13, rule, PO-spot-checked (Q5); SC-068]`. After the spot-check, should these go to #5 as candidate defaults? (DX-25)
   - *A0.1d annotation:* all four locators confirmed (items 3–6). PO answers 1–3 (issue #12): 5–10 years = Phase 1 evaluation window (D-001 input); "3 to 6 months as a minimum" = Phase 2 duration (D-002) with a 3-month source minimum, consistent with SC-079 (proposed SOURCE-CONFIRMED); ≥10 years = scan filter. Source readings only: D-001 / D-002 stay OPEN; the #5 / #9 candidate question stays open.
14. **Entry variants (D-007, M-009).** Pullback retest then next breakout `[SRC-15 07:19, rule; SC-070]`; second or third breakout signal and a buy stop "a few points" above the bar high `[SRC-17 19:11 / 20:04, rule, PO-spot-checked (Q5-r2, audio); SC-081, SC-082]`; 200-day SMA reset `[SRC-19 04:05, rule, caption-unverified; SC-093]`; Donchian 20 close signal with a %-of-range offset `[SRC-26, rule, attribution unconfirmed; SC-101]`. Which belong in D-007, and is a pullback entry in MVP scope? (DX-22)
15. **Earnings blackout (no canonical D-xxx covers this).** "We don't invest in any stock within 14 days of its earning report" `[SRC-16 08:06, rule, PO-spot-checked (Q5); SC-075]`. Should Apex warn or block near earnings? It would need an earnings-date source (D-015). (DX-29)
   - *A0.1d annotation:* "14" confirmed (item 12); SC-075 proposed SOURCE-CONFIRMED for the stated rule. Warn vs block stays open; no D-xxx is created.
16. **Level of SRC-14 (interview on a third-party channel).** PO answer Q1 covers captions from the author's official channel. SRC-14 is the author speaking on another channel ("Karen Newton - Business and Wealth Strategy"). Should it count as level 2 like SRC-12…SRC-25? Until then its claims (SC-057, SC-058, SC-060, SC-061, SC-062, SC-100) are capped at SOURCE-PARTIAL.
17. **Attribution of the TradingView scripts.** SRC-26…SRC-28 are published by TradingView user `Sublime_Trading`, whose profile links the `sublime_trading` X account that sublimetrading.io also links. No direct link from the site or a video was found. Can the PO confirm they are the author's? If yes, SC-101…SC-103 (Donchian 20 close signal, ATR 15 × 4, Trend Strength Filter) become level 2 text sources. (DX-19, DX-22, DX-28)
18. **Regime method and trend filter (D-012).** Four candidate methods (Q3 update) and two descriptions of the proprietary trend filter: Bollinger SD 1 / SD 2 zones `[SRC-27, rule, attribution unconfirmed; SC-103]` vs "price is above the 200 week simple moving average" `[SRC-25 02:16, rule, caption-unverified; SC-065]`. Which, if any, should D-012 use? Is a breadth measure in scope? (DX-27, DX-28)
19. **V1/V2 captions vs PO notes (SRC-03).** Both captions say "above the 200 day moving average closing price" `[SRC-12 05:24, SRC-13 02:46, rule, PO-spot-checked (Q5); SC-051, SC-053]`, while SRC-03 records "close above" (V1) and "above" (V2). Does the PO confirm the caption wording at those `mm:ss`? SRC-03 stays unchanged until then. (DX-24)
   - *A0.1d annotation:* caption wording confirmed by PO at SRC-12 05:24 / SRC-13 02:46; PO to close DX-24. SRC-03 is unchanged.

