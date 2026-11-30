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

1. **ATR stop period (D-008, M-012).** SRC-08 uses ATR over 5 days "just as an example" with multipliers 2–4. SRC-06 uses ATR over 7 days × 4. Which source-referenced example(s) should the review preset cite? (No value is proposed here; selection is A0.6 / #5.)
2. **Daily SMA50 exit (M-013, D-009).** No reached source states a Daily SMA50 breach exit. SRC-08 mentions an SMA stop without a period in the text, and SRC-06 says the 20sma helps time exits. Is there a source for M-013 as written? Otherwise, should its status be reviewed?
3. **Sideways market = stand aside (D-012).** SRC-04 Step 1 and SRC-08 Step 3 say to stand aside from stocks in a sideways S&P 500. `00` §4.1 treats a sideways no-entry rule as APEX-PROPOSAL. Should it be recorded as source-based? No reached source defines how bull/bear/sideways is classified. Is a method expected from the PO, or is it an Apex decision?
4. **Short side (D-013, M-016).** SRC-04 Step 1 and SRC-08 say the author shorts the weakest stocks in a bear market, and V2 §bullet 7 mentions bear alignment. `00` §2.3 says shorts are not part of the original 4PS. Which framing should the spec use? Does short stay out of MVP?
5. **Risk caps (D-010, D-011, M-014).** The sources give several limits that are not the same thing: risk per position 0.5–2%, per day 2–6%, max risk allocation 10–20% (SRC-05); 1% per added leg and never more than 1% per stock across legs (SRC-05); typically 1–2% (SRC-06); typically 2% or less (SRC-07, SRC-10); never more than 2% per investment and 20% across all investments (SRC-08). Which of these map to `risk_per_leg_pct`, `max_campaign_risk_pct` and `max_portfolio_open_risk_pct`?
6. **Phase 4 confirmation event (D-004, D-003).** SRC-06 says a daily bull flag confirms the breakout and calls the bull flag "Phase 3". Entry is above the high of the breakout bar that confirmed the bull flag. Is the confirmed bull flag the Phase 4 confirmation event, or a separate entry setup after it?
7. **Add-on trigger (D-010, M-015).** SRC-05 triggers a new 1% leg on a breakout above the previous leg's 1:1 target level. SRC-06 uses subsequent bull flags in Phase 4. Is one canonical, or are both allowed?
8. **Scanner / universe (D-014).** V1 §bullet 4 and V2 §bullet 4 list paid-scanner filters (outperforming S&P 500, above 200-day MA, volume around 1M and rising, breakout to highs). They differ on candidate list size (50–200 vs 200–300) and wording ("> 1M" vs "~1M"; "close above" vs "above"). SRC-08 lists new all-time highs and volume over 1 million. Should Apex's universe profile reproduce these filters? If so, which wording is canonical?
9. **Monthly "position vs prior-year high" (V1 §bullet 9).** It appears only in V1. Is it a required Monthly check or context only?
10. **Strong vs weak breakout (D-003).** SRC-06 says a strong breakout closes "near the high of the day". Should this be a breakout-quality criterion? The source gives no threshold.
11. **Image content.** Charts and screenshots in SRC-05…SRC-09 were not analysed. Should a follow-up review them (for example the SMA stop period in SRC-08)?
