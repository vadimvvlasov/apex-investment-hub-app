# Source research — A0.1 Extract source rules

**Task:** A0.1 (issue #2). **Type:** research. **Prepared:** 2026-11-30.

This pack records what the 4PS sources actually say. It upgrades no rule status, sets no
thresholds and closes no decision. Statuses here are **proposals** for the Product Owner
(`00-MASTER-SPEC.md` §0.1). Decisions are cited by their `00` §17 IDs (D-001…D-016) only.

| File | Content |
|---|---|
| `README.md` | Source index, access log, method, PO questions |
| `claims.md` | Claim table (SC-xxx), topic coverage, M-001…M-016 registry check, `01` §6 parameter check |
| `discrepancies.md` | Source-vs-source and source-vs-spec differences |
| `sources/video-notes-po.md` | PO notes on V1/V2, copied verbatim from issue #3 |

## 1. Source index

Access date for every row: **2026-11-30**.

| ID | Title | URL / repo path | Type | Access result | How accessed / reason |
|---|---|---|---|---|---|
| SRC-01 | V1 — Sublime Trading, "This 2-Step Process Finds Stocks That Climb 80%+" (published 2025-06-26) | https://www.youtube.com/watch?v=z_C6g7Rncdk | video-notes | PARTIAL | Content accessed **only via the PO notes file SRC-03**. The video was not watched. HTTP fetch of the YouTube page returned metadata only (title and publish date match the notes), behind a consent page; no transcript or captions were retrieved. No timecodes exist. |
| SRC-02 | V2 — Sublime Trading, "This 2-Step Process Finds Stocks That Climb 80%+" (published 2024-07-26) | https://www.youtube.com/watch?v=sYS9NHEi_Ok&list=PLjrCxtESqNv-ds3mcdCrW6QZwTkCV56OZ | video-notes | PARTIAL | Same as SRC-01: content accessed only via SRC-03; video not watched; page metadata only; no transcript; no timecodes. |
| SRC-03 | PO notes on V1 and V2 (PO-confirmed summary, not a verbatim transcript) | `docs/source-research/sources/video-notes-po.md` (copy of https://github.com/vadimvvlasov/apex-investment-hub-app/issues/3#issuecomment-7269784511) | video-notes | REACHED | Fetched with `gh api …/issues/comments/7269784511`; copied verbatim. `00` §0.3 level 1. Locators: `V1 §bullet N`, `V2 §bullet N`, `V1 §summary`, `V2 §summary`, `§differences`. |
| SRC-04 | The Ultimate Stock Market Blueprint (complete, 2 pages, per PO) | `docs/The Stock Market Blueprint.pdf` | pdf | REACHED | Text extracted with `pdftotext -layout`. Page 1: title, introduction, list of three steps. Page 2: Step 1–3 detail. Images (if any) not analysed. |
| SRC-05 | Zaheer Anwari, "The Risk Management Rules Behind My 30% Annual Stock Market Returns" (Substack, 2025-10-13) | https://sublimetrading.substack.com/p/the-risk-management-rules-behind | article | REACHED | HTTP GET, HTML converted to text. Full article text available without login. Chart screenshots not analysed (text only). |
| SRC-06 | Zaheer Anwari, "How I Turn 80% Stock Gains Into Long-Term Wealth" (Substack, 2025-09-24) | https://sublimetrading.substack.com/p/how-i-turn-80-stock-gains-into-long | article | REACHED | As SRC-05. Chart screenshots not analysed. |
| SRC-07 | Zaheer Anwari, "I Find Stocks That Climb Over 80% In 12 Months Using A Little-Known Chart Pattern" (Substack, 2025-08-03) | https://sublimetrading.substack.com/p/i-find-stocks-that-climb-over-80 | article | REACHED | As SRC-05. Chart screenshots not analysed. |
| SRC-08 | Sublime Trading, "How To Buy Stocks In 5 Simple Steps" (sublimetrading.io blog, published 2022-01-28) | https://sublimetrading.io/how-to-buy-stocks-in-5-simple-steps/ | article | REACHED | HTTP GET, HTML converted to text. Full text. Images and the referenced "9 Questions" broker PDF not analysed. |
| SRC-09 | Zaheer Anwari, LinkedIn post "Cocoa is back on the radar…" (4PS sequence and phase reset) | https://www.linkedin.com/posts/zaheeranwari_cocoa-is-back-on-the-radar-broken-out-from-activity-7275843338732277760-Hxtt | post | REACHED | HTTP GET without login; full post text returned. Some comments are behind the login wall (not needed). Chart image not analysed. |
| SRC-10 | sublimetrading.io — "Frequently Asked Questions" section | https://sublimetrading.io/ (FAQ section of the home page) | web page | REACHED | `https://sublimetrading.io/faq/`, `/faqs/`, `/faq-2/`, `/frequently-asked-questions/` all returned HTTP 404. The FAQ is a section of the home page; fetched there by HTTP GET. |
| SRC-11 | Paid / login-only author materials (courses, members area, paid scanner, "9 Questions" PDF, compound calculator) | e.g. `members.sublimetrading.io`, `community.sublimetrading.io` | web page | UNREACHABLE | Out of scope by PO decision (issue #2, PO answers §4): paid or login-only. Not attempted. |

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
- Quotes from third-party material are 25 words or fewer.
- Each numeric value in `claims.md` carries its source locator and a `rule` / `example` flag.
  Values that differ between sources are listed separately in `discrepancies.md`, not merged.
- `SOURCE-CONFIRMED` is proposed only when the locator points to a `REACHED` source (SRC-03…SRC-10).
  Video claims cite SRC-03 (the reached notes file), with locator `V1/V2 §bullet N`.
- The status column is a proposal. `01` §2 and `00` §3.3 are unchanged.

## 3. PO questions raised by this research

Numbers below carry their source inline as `[SRC-xx locator, flag; SC-xxx]`. A number from the spec
is marked `[spec, not a source]`. No value is proposed here; threshold selection belongs to #5 (A0.6).

1. **ATR stop period (D-008, M-012).** SRC-08 uses ATR over 5 days "just as an example", with multipliers 2–4 `[SRC-08 "A Well Placed Initial Stoploss", example; SC-024]`. SRC-06 uses ATR over 7 days × 4 `[SRC-06 "Cut Losers Short", example; SC-025]`. Which source-referenced example(s) should the review preset cite? (DX-01)
2. **Daily SMA50 exit (M-013, D-009).** No reached source states a Daily SMA50 breach exit. SRC-08 mentions an SMA stop without a period in the text, and SRC-06 says the 20sma helps time exits `[SRC-06 "Where I Enter…", example; SC-027]`. Is there a source for M-013 as written? Otherwise, should its status be reviewed? (DX-02)
3. **Sideways market = stand aside (D-012).** SRC-04 Step 1 and SRC-08 Step 3 say to stand aside from stocks in a sideways S&P 500. `00` §4.1 treats a sideways no-entry rule as APEX-PROPOSAL. Should it be recorded as source-based? No reached source defines how bull/bear/sideways is classified. Is a method expected from the PO, or is it an Apex decision? (DX-06)
4. **Short side (D-013, M-016).** SRC-04 Step 1 and SRC-08 say the author shorts the weakest stocks in a bear market, and V2 §bullet 7 mentions bear alignment. `00` §2.3 says shorts are not part of the original 4PS. Separately, `00` §3.3 rates mirrored short rules AMBIGUOUS / APEX-EXTENSION, while `01` M-016 rates them SOURCE-PARTIAL. Which framing and which status should the spec use? Does short stay out of MVP? (DX-05)
5. **Risk caps (D-010, D-011, M-014).** The sources give several limits that are not the same thing (DX-04):
   - risk per position 0.5%–2%, per day 2%–6%, max risk allocation 10%–20% `[SRC-05 "My Risk Management Framework", rule; SC-033]`;
   - a 1% risk allocation per leg, and never more than 1% per stock across legs `[SRC-05 "How I Average Over 30%/Year…", rule; SC-035]`;
   - typically 1%–2% `[SRC-06 "Cut Losers Short", example; SC-036]`;
   - typically 2% or less `[SRC-07 "Part 2", rule; SC-037]` and `[SRC-10 FAQ "How risky is investing?", rule; SC-039]`;
   - never more than 2% per investment and 20% across all investments `[SRC-08 "Step 4 › Risk Management", rule; SC-038]`.

   Which of these map to `risk_per_leg_pct`, `max_campaign_risk_pct` and `max_portfolio_open_risk_pct`?
6. **Phase 4 confirmation event (D-004, D-003).** SRC-06 says a daily bull flag confirms the breakout and calls the bull flag "Phase 3". Entry is above the high of the breakout bar that confirmed the bull flag. Is the confirmed bull flag the Phase 4 confirmation event, or a separate entry setup after it? (SC-010, SC-021)
7. **Add-on trigger (D-010, M-015).** SRC-05 triggers a new leg with a 1% risk allocation on a breakout above the previous leg's 1:1 risk-to-reward target level `[SRC-05 "How I Average Over 30%/Year…", rule; SC-030]`. SRC-06 uses subsequent bull flags in Phase 4. Is one canonical, or are both allowed? (DX-10)
8. **Scanner / universe filters: no canonical D-xxx covers this.** `00` §17 D-014 covers *fundamental* filters only, and no other `00` §17 ID covers technical scanner/universe filters.
   - V1 lists ~20,000 stocks → 50–200 candidates, with "volume > 1M" and "close above 200-day MA" `[SRC-03 V1 §bullet 4, rule (filters) / example (counts); SC-044]`.
   - V2 lists ~20,000 → 200–300, with "volume ~1M" and "above 200-day MA" `[SRC-03 V2 §bullet 4, rule (filters) / example (counts); SC-045]`.
   - SRC-08 lists new all-time highs and volume over 1 million `[SRC-08 "Step 2", rule; SC-046]`.

   (a) Should Apex's universe profile reproduce these filters? If so, which wording is canonical? (b) Should the technical scanner/universe filters go under an existing decision (for example a wider D-014), or under a new decision ID that the PO assigns? (DX-08, DX-09)
9. **Monthly "position vs prior-year high" (V1 §bullet 9).** It appears only in V1. Is it a required Monthly check or context only? (DX-11)
10. **Strong vs weak breakout (D-003).** SRC-06 says a strong breakout closes "near the high of the day". Should this be a breakout-quality criterion? The source gives no threshold. (SC-020)
11. **Image content.** Charts and screenshots in SRC-05…SRC-09 were not analysed. Should a follow-up review them (for example the SMA stop period in SRC-08)?
