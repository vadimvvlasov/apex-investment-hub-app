# Lead verification — A0.1c (issue #7)

Leads L1–L23 come from two PO comments on issue #7. They restate LLM-generated summaries of the channel.
**The summaries are not a source and are never cited here.** Each lead was checked only against the primary
sources in `README.md` §1 (SRC-01…SRC-29). A lead with no primary locator is `NOT FOUND in reviewed sources`,
even if both summaries agree.

Verdicts:
- `VERIFIED` — a reviewed primary source states the lead in substance. Numbers from captions stay
  `caption-unverified` (README §2.1), so a VERIFIED lead does not raise any status above SOURCE-PARTIAL.
- `PARTIAL` — part of the lead is supported, or the only source is `attribution unconfirmed` (SRC-26…SRC-28).
- `CONTRADICTED` — reviewed sources state different values or a different rule.
- `NOT FOUND in reviewed sources` — no primary locator in the 14 videos and pages reviewed.
- `OUT-OF-SCOPE` — the answer is in paid, invite-only or login-only material (same PO rule as SRC-11).

"Reviewed sources" = the A0.1 pack (SRC-03…SRC-10) plus the A0.1c videos and pages (SRC-12…SRC-29). It is not the
whole channel (README §1a).

| Lead | Lead (as stated in the PO comment) | Verdict | Primary locator(s) | Claim / DX IDs | Note |
|---|---|---|---|---|---|
| L1 | 16-point checklist: 6 monthly / 4 weekly / 6 daily | PARTIAL | SRC-14 07:15, 07:54 | SC-058 | A "16 point checklist" across three timeframes is in the interview captions (16: caption-unverified). The 6/4/6 split is not found. The LinkedIn post named in the lead returned 404 and is a third-party lead (SRC-29). |
| L2 | Buy only when M+W+D are all bullish; short when all bearish; no intraday charts | VERIFIED | SRC-14 08:47, 08:56, 08:11; SRC-13 05:17; SRC-21 02:09 | SC-056, SC-057, SC-059; DX-30 | Shorting conflicts with `00` §2.3 (DX-05, DX-30). |
| L3 | Price above SMA200 (D, W) and SMA50 (W); sometimes SMA20 daily | VERIFIED | SRC-21 07:20, 08:51; SRC-22 12:39; SRC-12 11:02; SRC-06 checklist | SC-014, SC-015, SC-055, SC-092 | Daily 50 SMA is also in the checklist. Caption periods are caption-unverified; SRC-06 text confirms them. |
| L4 | Stop / trailing stop = ATR(15) × 4 (or ≥4) | PARTIAL | SRC-26 "How is the stoploss price produced?"; SRC-15 07:40, 07:53 | SC-071, SC-102; DX-19 | "ATR 15 x 4" is stated word for word in a TradingView script description by user `Sublime_Trading` (attribution unconfirmed). Captions give "at least a 4X multiplier" with no period. Conflicts with SRC-06 (7 days × 4) and SRC-08 (5 days, 2–4). |
| L5 | Trend Strength Filter = two Bollinger sets (20, close; SD 1 and 2), green/red/grey zones; weekly + daily | PARTIAL | SRC-27 "How is the trailing stoploss produced?", "What is the best timeframe…"; SRC-25 02:16; SRC-24 06:01 | SC-065, SC-098, SC-103; DX-28 | SD 1 / SD 2, three colour zones and weekly+daily use are on the SRC-27 page (attribution unconfirmed). Period 20 and the close input are not stated there. Captions describe the filter differently (price above the 200-week SMA). |
| L6 | Entry = daily close above Donchian(20) high (short: below low) | PARTIAL | SRC-26 "What does this script do?"; SRC-17 19:11, 20:04 | SC-081, SC-082, SC-101; DX-22 | The Donchian 20 close signal is on the SRC-26 page (attribution unconfirmed), with entry at bar high + % of range. Captions use a "breakout signal" tool and enter above the breakout-bar high; the Donchian 20 named in captions (SRC-17) is the stop, not the entry. |
| L7 | Scanner daily after close, ~15–20k instruments, 11 sectors → 100–200 (sometimes 50–500); ATH / near-ATH; RS vs market; strong sectors | VERIFIED | SRC-14 03:49, 04:48, 06:02; SRC-15 04:07, 05:13, 05:20; SRC-17 02:16; SRC-12 04:25 (outperforming the market) | SC-060, SC-061, SC-068, SC-085; DX-21 | All parts found except "near-ATH" (sources say new / record highs) and the exact "50–500" range (SRC-17: "around 50 … hundreds"). Counts caption-unverified; other videos give other counts (DX-21). |
| L8 | Scanner volume > 1M shares; ≥10 years of history (sometimes 5–10) | VERIFIED | SRC-15 05:13; SRC-12 05:34; SRC-13 02:48; SRC-22 08:51; SRC-24 05:40; SRC-08 "Step 2" | SC-046, SC-051, SC-053, SC-068, SC-078; DX-25 | Volume > 1 million is also in SRC-08 text. "At least 10 years of History" (SRC-15) and "5 to 10 years" (SRC-24) are caption-unverified. |
| L9 | Phase 1: 5–10+ years of history; Phase 2 base ≥3–6 months | VERIFIED | SRC-24 05:40, 05:45; SRC-19 03:01 | SC-078, SC-079; DX-25 | Caption-unverified. Spot-check items 6–8 in the PR. |
| L10 | Risk ≤2% per position; total ~20%; ~10 positions | PARTIAL | SRC-15 07:59; SRC-08 "Step 4 › Risk Management"; SRC-10 FAQ; SRC-18 00:21 | SC-038, SC-039, SC-072, SC-089; DX-04 | 2% / 20% verified (SRC-08 text; captions agree). "~10 positions" not found; SRC-15 says take more positions and spread risk. |
| L11 | Add only to winners after ~1R; never average down | VERIFIED | SRC-15 08:20; SRC-20 09:01; SRC-06 "Cut Losers Short"; SRC-05 "How I Average…" | SC-030, SC-032, SC-073, SC-096 | "One to one risk to reward" is caption-unverified; SRC-05 text gives the 1:1 target level. |
| L12 | Several trailing stops hit = possible market top → rebalance; rebalance every 12–18 months | PARTIAL | SRC-14 17:20, 17:28, 20:37; SRC-20 09:46 | SC-062, SC-096; DX-23 | First half verified (SRC-14 is capped at SOURCE-PARTIAL). No fixed 12–18-month rebalance schedule found; SRC-14 20:37 says a trend can last 12–18 months before a deep correction. |
| L13 | Proprietary tools pyHL, mPiv9, wTF50/dTF50, BoS D40 (MetaStock toolkit) | OUT-OF-SCOPE | SRC-22 12:10 (pyHL only); SRC-22 07:03 (MetaStock named as a scanner) | SC-091 | pyHL = previous-year high/low (public, SC-091). mPiv9, wTF50/dTF50, BoS D40: not found in reviewed sources; tool internals are paid material (SRC-11). |
| L14 | Funnel ~10,000 → 300–400 → 10–20 → ~4 | CONTRADICTED | SRC-22 10:05, 15:26, 15:54; SRC-15 05:20, 06:58; SRC-16 10:57; SRC-12 06:07; SRC-13 03:12; SRC-14 06:02 | SC-052, SC-054, SC-061, SC-069; DX-21 | Reviewed sources give other counts (e.g. 8,000 → 50–300 → 20–50 → 5–10; 20,000 → 100–200 → 5–10; final 3–5). None matches the lead's numbers. |
| L15 | Breadth: % of US stocks above the 200-day MA; 42–56% cited | PARTIAL | SRC-22 08:29, 08:38 | SC-064; DX-27 | Qualitative breadth reading found (majority above / below daily and weekly 200 SMA; mix = sideways). No percentage and no "42–56%" found. |
| L16 | Stop = ATR(5) × 2–4 (usually 4) from entry; ATR trailing | PARTIAL | SRC-08 "A Well Placed Initial Stoploss", "Exit Management"; SRC-15 07:40, 07:53 | SC-024, SC-026, SC-071; DX-19 | ATR(5) × 2–4 is SRC-08's example (already in A0.1). "Usually 4" not found; captions say "at least 4" and "regularly … greater than four". Conflicts with L4 / SRC-06 (DX-19). |
| L17 | S&P 500 as the market barometer | VERIFIED | SRC-04 p.2 Step 1; SRC-14 13:11; SRC-25 01:58–03:34; SRC-12 04:46 | SC-042, SC-065, SC-100; DX-27 | — |
| L18 | Two entry types: breakout, and pullback followed by continuation | VERIFIED | SRC-15 07:19; SRC-19 04:05; SRC-22 09:50 | SC-070, SC-093, SC-095; DX-22 | Pullback variants: retest of the breakout point, 200-day SMA reset, pullback to major support/resistance. |
| L19 | Holding period 12–24 months in a strong trend | VERIFIED | SRC-14 08:33; SRC-17 24:41; SRC-08 "Step 1" | SC-009, SC-086; DX-18, DX-23 | Caption values are caption-unverified; 12–18 months is the more frequent wording. Examples, not a rule. |
| L20 | End-of-day close analysis; D/W/M charts; daily minimum | VERIFIED | SRC-24 07:09; SRC-21 02:09; SRC-14 03:49; SRC-08 "Step 1" | SC-016, SC-059, SC-099 | — |
| L21 | TradingView scripts: PoC, Trend Strength Filter, Donchian Breakout Signals | PARTIAL | SRC-26; SRC-27; SRC-28 | SC-101, SC-102, SC-103, SC-104 | All three exist under TradingView user `Sublime_Trading`; attribution unconfirmed (README §2.1). PoC is invite-only; its formula is out of scope. |
| L22 | Markets: US and UK stocks, FX, commodities | VERIFIED | SRC-21 04:46; SRC-22 01:57 | SC-097 | Context only. SRC-21 also names cryptocurrencies. |
| L23 | Seasonality: pullbacks in February and September | NOT FOUND in reviewed sources | — | — | No reviewed caption or page mentions seasonal pullbacks. |
