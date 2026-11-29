# Investment Decision System — Naming, Scope & MVP Specification

## 1. Web App Naming & Branding

### Top Recommendation: **ApexLedger** (or **ApexTrend**)
* **Why it works:** Captures the core philosophy of the strategy—identifying market leaders at their peaks/breakouts (*Apex*) and managing a concentrated, disciplined portfolio with institutional clarity (*Ledger*). Short, memorable, professional, and fits a React + TradingView financial analytics dashboard.

### Alternative Name Options
| Name | Concept & Vibe | Best For |
| :--- | :--- | :--- |
| **ApexLedger** *(Recommended)* | Combines "Apex" (market leaders, multi-year highs, breakouts) with "Ledger" (disciplined risk & portfolio tracking). | Balanced, institutional-grade decision & portfolio tool. |
| **VanguardPulse** / **TrendPulse** | Focuses on trend momentum, market regime detection, and Relative Strength leadership. | Emphasizing technical screening and market regime tracking. |
| **SignalVault** | Directly nods to the PDF's *"H.O.T Assets Vault"* and high-probability signal filtering. | Staying closest to the original *Stock Market Blueprint* terminology. |
| **SublimeScope** | Combines the blueprint's emphasis on *"Sublime Discretion"* with precision market scanning (*Scope*). | Highlighting the hybrid automated scanner + human checklist workflow. |
| **Catalyst90** | References breakout catalysts and the *"60–90 minutes/week"* low-noise management workflow. | Positioning around time efficiency and end-of-day (EOD) trend following. |

---

## 2. Executive Summary & Core Parameters

A **Decision Support System** designed for long-term trend following on US equities. It automates market regime detection, fundamental quality gating, and multi-timeframe technical screening while preserving human discretion for final trade selection and disciplined portfolio risk management.

| Parameter | Approved Specification |
| :--- | :--- |
| **System Type** | Investment Decision System (Analytics, Screening, Manual Checklist & Portfolio Risk Tracker; no automated trade execution) |
| **Market Universe** | US Equities (**NYSE + NASDAQ**), All Market Caps |
| **Liquidity & Price Floors** | Stock Price **$\ge \$5$**, Average Daily Dollar Volume **$\ge \$5\text{M}$** |
| **Strategy & Horizon** | **Long + Short** (regime-dependent), **Long-Term Trend Following** (holding months to years) |
| **Portfolio Concentration** | Concentrated portfolio of **5–10 positions** (compounding winners, avoiding over-diversification) |
| **Tech Stack** | **Frontend:** React + TradingView Charts (Lightweight Charts / Widget)<br>**Backend:** Python + `yfinance` + Local Cache<br>**Export:** CSV / JSON |
| **Update Frequency** | **Daily EOD** (automated batch run after US market close) + Manual Trigger button |

---

## 3. Functional Architecture (3 Core Modules)

### Module 1: Market Regime Engine (S&P 500)
Determines overall market conditions before any individual stock positions are considered:
* **Timeframes:** Daily + Weekly charts of the **S&P 500**.
* **Methodology:** Technical evaluation combining Moving Averages, trend direction, and price structure (higher highs / higher lows vs. lower highs / lower lows).
* **Regime States & Rules:**
  * **Bull Regime:** High-probability environment $\rightarrow$ Search for **Long** setups in market leaders.
  * **Bear Regime:** High-probability environment $\rightarrow$ Search for **Short** setups in weakest breakdowns.
  * **Sideways / Mixed Regime:** Low-probability environment $\rightarrow$ **Stand Aside** (protect capital, halt new entries).

---

### Module 2: Multi-Stage Screening & Manual Filtration
Narrows down 8,000+ US tickers into a focused daily shortlist through four sequential gates:

1. **Stage 1 — Universe & Liquidity Filter:**
   * Exchanges: NYSE, NASDAQ
   * Price $\ge \$5.00$
   * Average Daily Dollar Volume $\ge \$5,000,000$
2. **Stage 2 — Fundamental Quality Gate (Excludes Weak Businesses):**
   * *Role:* Acts strictly as a pass/fail quality filter so fundamentals do not override price action.
   * **Revenue Growth:** 3-Year Revenue $\text{CAGR} \ge 20\%$.
   * **Flexible Debt Assessment:** Context-aware evaluation based on business model (debt service coverage for profitable firms; cash runway, debt maturities, and dilution risk for unprofitable growth firms).
   * **Improving Profitability (Combined):** Current net profitability is *not* required, provided the business shows improving **Gross Margin**, **Operating Margin**, and **Free Cash Flow (FCF)** trajectory.
3. **Stage 3 — Technical Ranking & Setup Detection (Weekly + Daily):**
   * **Trend Filter:** Price structure + Moving Averages alignment across Weekly (primary trend) and Daily (setup structure) timeframes.
   * **Relative Strength (RS):** Multi-period composite ranking measuring performance vs. S&P 500 over **3, 6, and 12 months**.
   * **Consolidation & Breakout Detection:** Flexible consolidation duration adapted to trend strength, segmented into two actionable tabs:
     * **Pre-Breakout:** Strong leaders forming tight bases/consolidations near resistance/support.
     * **Breakout:** Confirmed close beyond the consolidation boundary backed by a volume spike above average.
4. **Stage 4 — Manual Filtration (`Sublime Discretion`):**
   * Interactive **Candidate Card** featuring an embedded **TradingView Chart** alongside a structured **Strategy Checklist** (plus custom tags/notes) to validate chart quality before adding to the Watchlist or Portfolio.

---

### Module 3: Portfolio & Risk Management
Designed for disciplined execution, capital preservation, and compounding:

* **Position Sizing Calculator:**
  * Calculates exact share count automatically from a **Fixed % Risk per Trade** (default **$1.0\%$** of total account equity, user-configurable) and the distance between Entry Price and Initial Stop-Loss.
* **Hybrid Exit Framework:**
  * **Initial Stop-Loss:** Hard risk boundary set at entry.
  * **Trailing Stop:** Dynamic trend-following exit to lock in gains as the trend develops (no fixed Take-Profit cap, allowing winners to compound).
* **v1 Core Tracker:**
  * Active positions dashboard (5–10 slots), current stop levels, unrealized P&L, and total open portfolio risk exposure.
* **v2 Roadmap Expansion:**
  * Full trade lifecycle journal (*R-multiple* tracking), partial profit-taking logs, automated stop/trend alerts, and historical *H.O.T. Assets Vault*.

---

## 4. MVP Implementation Roadmap

### Iteration 1: Data Pipeline & Screener Engine (Python)
* Fetch and maintain NYSE/NASDAQ ticker universe.
* Build local caching layer over `yfinance` (to respect rate limits and speed up daily EOD batch processing).
* Implement Market Regime classifier, Fundamental Quality Gate, Multi-Period RS ranker, and Pre-Breakout / Breakout detectors.
* Export structured results to JSON/CSV.

### Iteration 2: Decision Support UI (React + TradingView)
* **Market Regime Header:** Clear visual status of S&P 500 (Bull / Bear / Sideways) with Weekly/Daily breakdown.
* **Screener Workspace:** Filterable and sortable tables for `Pre-Breakout` and `Breakout` candidates with RS scores and fundamental badges.
* **Inspection Drawer / Page:** TradingView chart integration + interactive manual verification checklist + CSV/JSON export.

### Iteration 3: Portfolio & Risk Tracker
* Position sizing calculator (1% default risk rule).
* Open positions table with Initial Stop-Loss, Trailing Stop updates, and total portfolio heat/risk metrics.