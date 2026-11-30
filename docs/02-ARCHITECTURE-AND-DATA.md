# Apex V2 — Architecture & Data Specification

## 1. Architecture decision baseline

Use a modular monolith first. Avoid microservices until real scaling, deployment or team boundaries require them. Domain logic is framework-independent and testable without browser, database or provider connectivity.

```text
React / TypeScript UI
        |
Typed Application API / Query Layer
        |
Application Services
  |      |       |       |       |
Data  Phase   Screener  Risk  Portfolio/Journal
  |      |       |       |       |
Domain Engines + Strategy Profile Registry
        |
Repositories / PostgreSQL / Cache
        |
Provider Adapters + Background Jobs
```

## 2. Bounded contexts

- Instruments & Universe
- Market Data & Corporate Actions
- Indicators & Market Regime
- 4PS Phase Cycles
- Screening & Relative Strength
- Entry Setup
- Risk & Strategy Profiles
- Portfolio Campaigns
- Journal & Audit
- Backtest & Paper

## 3. Persistence baseline

PostgreSQL canonical store. Object storage may hold raw vendor extracts and backtest artifacts. Cache is disposable and never the only copy of a decision or position.

Recommended logical tables:

- `instruments`, `instrument_identifiers`, `universe_memberships`
- `data_providers`, `market_data_bars`, `corporate_actions`, `data_ingestion_runs`
- `indicator_snapshots`, `market_regime_snapshots`
- `strategy_profiles`, `strategy_profile_versions`, `methodology_rules`
- `phase_cycles`, `phase_assessments`, `phase_transition_events`
- `screener_runs`, `screener_results`, `candidate_reviews`
- `entry_setups`, `setup_evidence`
- `trade_intents`, `risk_previews`
- `position_campaigns`, `position_legs`, `stop_history`, `exit_events`
- `journal_events`, `audit_events`
- `backtest_runs`, `backtest_trades`, `paper_fills`

Use UUID/ULID identifiers. Store timestamps in UTC and retain exchange timezone/session metadata. Store money and prices with decimal-safe types; do not use binary floating-point for persisted accounting values.

## 4. Data contracts

Every source-derived value must include:

- source/provider id;
- instrument id;
- source timestamp / bar end;
- ingestion timestamp;
- timeframe and adjustment mode;
- quality status (`valid`, `provisional`, `stale`, `missing`, `revised`, `invalid`);
- provenance to raw bar or source record.

Raw OHLCV and adjusted OHLCV must never be silently mixed. Corporate actions must be handled consistently across price and volume series. Indicator snapshots must reference exact input bars and calculation version.

## 5. Indicator correctness

- SMA(N) needs N valid observations; return `null` before that.
- SMA200 requires 200 bars, not a shortened rolling approximation.
- ATR calculation must state period and method (e.g. Wilder smoothing vs simple average); profile locks method.
- No indicator may use unfinished bars for a confirmed signal.
- Benchmark and instrument calendars must align; missing holidays must not be interpreted as missing trading sessions.
- Formula tests must include hand-calculated reference fixtures.

## 6. Provider interfaces

```ts
interface MarketDataProvider {
  readonly providerId: string;
  getInstruments(query: InstrumentQuery): Promise<Instrument[]>;
  getHistoricalBars(query: HistoricalBarsQuery): Promise<MarketDataBar[]>;
  getLatestQuote(instrumentId: string): Promise<QuoteSnapshot>;
  getCorporateActions(instrumentId: string, range: DateRange): Promise<CorporateAction[]>;
  getFundamentals?(instrumentId: string, asOf: string): Promise<FundamentalSnapshot[]>;
}
```

Provider-specific DTOs are validated and mapped at adapter boundary. API key is server-side only. Retries must respect rate limits and be idempotent. Provider failure must not trigger mock fallback.

## 7. API error semantics

Typed errors include:
`INSUFFICIENT_HISTORY`, `STALE_DATA`, `MISSING_BAR`, `PROVIDER_UNAVAILABLE`, `UNSUPPORTED_INSTRUMENT`, `RULE_NOT_APPROVED`, `PHASE_NOT_CONFIRMED`, `TIMEFRAME_MISMATCH`, `RISK_LIMIT_EXCEEDED`, `MOCK_DATA_NOT_ALLOWED`, `DUPLICATE_EVENT`, `INVALID_TRANSITION`.

## 8. Security and licensing

- API credentials only in server secrets.
- Enforce authorization on all write endpoints.
- Record actor identity for overrides and portfolio mutations.
- Review vendor contract for caching, redistribution, derived data, historical use and display rights.
- Data provider selection is an ADR, not a hardwired import in domain code.
