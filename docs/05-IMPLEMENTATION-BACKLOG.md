# Apex V2 — Implementation Backlog

Работа ведётся небольшими задачами. Один task — один изолированный проверяемый результат. Coding agent не начинает зависимый task до прохождения acceptance criteria предыдущего.

## EPIC A — Methodology Freeze

**A0.1 — Extract source rules**  
Сверить два видео, Stock Market Blueprint и публичные материалы; записать timestamps, quotes/paraphrases, правила, расхождения и степень подтверждения.  
*Acceptance:* все P0 методические решения имеют source reference и status.

**A0.1d — Apply PO spot-check (Q5) to caption-derived claims**  
Применить PO spot-check (Q5, вердикт в issue #7) и PO answers (issue #12) к research pack A0.1c в `docs/source-research/` и к labels в `docs/parameter-research/protocol.md` (issue #12).  
*Acceptance:* verified caption numbers re-marked per locator; no M-xxx/D-xxx status changed; Q16/Q17 stay open; D-001/D-002 stay OPEN (D-001 reading of items 3–4 and 6 recorded only as a source reading, per PO answers on issue #12).

**A0.2 — Resolve Phase 1–4 criteria**  
Определить measurable criteria для Phase 1 history, Phase 2 base, Phase 3 breakout, Phase 4 confirmation.  
*Acceptance:* нет неразрешённых MUST-порогов в автоматическом rule engine.

**A0.3 — Resolve entry/Bull Flag rules**  
Формализовать pole/flag, pullback, duration, breakout bar, trigger, expiry and failed setup.  
*Acceptance:* позитивные/негативные fixtures вручную утверждены.

**A0.4 — Resolve risk and exit profiles**  
Зафиксировать risk-per-leg/campaign/portfolio, initial stop, trailing stop, SMA50 exit and support exception.  
*Acceptance:* одна выбранная paper profile и отдельные альтернативы; все версии immutable.

**A0.5 — Resolve long/short scope**  
Зафиксировать long baseline и решить судьбу short mirrored profile.  
*Acceptance:* short выключен по умолчанию, если отдельный профиль не утверждён.

**A0.6 — Parameter research protocol**  
До любого backtest зафиксировать search space (SC-xxx / APEX-PROPOSAL), windows, metrics, anti-overfit и integrity rules, data/sandbox options для открытых параметров D-001…D-012 (`docs/parameter-research/protocol.md`, issue #5).  
*Acceptance:* protocol утверждён PO до запуска A0.6b; ни один threshold не принят, ни один M-xxx/D-xxx не изменён.

**A0.6b — Run parameter research experiments**  
Запустить эксперименты по утверждённому A0.6 protocol в research-only sandbox (issue #9).  
*Acceptance:* результаты с run manifest, plateau/instability/concentration flags переданы PO как APEX-PROPOSAL evidence; defaults задаются только отдельными решениями PO.

**A0.6c — Loss attribution and price-derived stock quality**  
Атрибуция убытков reference-конфигурации #9 (development 2000-2017) и проверка ценовых характеристик «качества» акций; protocol `pr-0.4` (`docs/parameter-research/protocol-pr-0.4.md`) утверждается PO до любых запусков (issue #20; ID #15 переименован в A0.6d).  
*Acceptance:* результаты — evidence only, с manifest, hold-out 2018+ не открыт, survivorship явно помечен; ни один threshold не принят, ни один M-xxx/D-xxx не изменён.

**A0.6f — Exit losses and cash-skip attribution**  
Описательный разбор выходов и пропусков по cash у reference-конфигурации #9 (development 2000-2017) и 7 заранее зарегистрированных гипотез (4 альтернативных exit-модели из `pr-0.3` §3.7, 3 rank-only порядка входов в один bar); protocol `pr-0.5` (`docs/parameter-research/protocol-pr-0.5.md`) утверждён PO до запусков, результаты в `docs/parameter-research/results/a0.6f/` (issue #23).  
*Acceptance:* результаты — evidence only (U0, survivorship-biased), с manifest и ссылкой на approval PO, hold-out 2018+ не открыт, бюджет запусков 125 не превышен; ни один threshold не принят, ни один M-xxx/D-xxx не изменён, ни одно правило выхода/порядка не принято.

**A0.6g — Sizing and exposure follow-up, cash limits vs buy-and-hold**  
Описательный разбор экспозиции и простоя капитала reference-конфигурации #9 (development 2000-2017), декомпозиция reference -> relaxed-cash -> buy-and-hold U0 и 2 заранее зарегистрированные гипотезы по `risk_per_leg_pct` (H-G1: 0.5 % против 1 %, H-G2: 2 % против 1 %, значения из `pr-0.3` §3.8) с контролями buy-and-hold U0 и 100 random-subset draws на плечо; protocol `pr-0.6` (`docs/parameter-research/protocol-pr-0.6.md`) утверждён PO до запусков, результаты в `docs/parameter-research/results/a0.6g/` (issue #25).  
*Acceptance:* результаты — evidence only (U0, survivorship-biased, «upper bound, not a rule» для relaxed-cash и изменённой экспозиции), с manifest и ссылкой на approval PO, hold-out 2018+ не открыт, бюджет запусков 209 не превышен; ни один threshold не принят, ни один M-xxx/D-xxx не изменён (D-010 / D-011 остаются OPEN), ни одно правило sizing/экспозиции/лимитов не принято.

**A0.6i — Evaluate survivorship-free research dataset (Option B, free sources only)**  
Оценка бесплатных источников для survivorship-free / survivorship-reduced research-датасета (protocol §7 Option B): цены с delisted names, исторический состав S&P 500 и S&P 400 по датам, лицензии и ToS, fit и effort, decision brief для нового D-018; только публичные страницы, без аккаунтов, ключей и скачивания данных; deliverable `docs/parameter-research/option-b/README.md` (issue #16). Решение PO записывается в A0.6k (#27), snapshot и re-runs — A0.6l (#28).  
*Acceptance:* критерии прослежены до spec refs; каждая ячейка таблицы кандидатов с URL и датой доступа или `not stated publicly`; D-018 brief с `APEX-PROPOSAL` (не решение); D-015 / D-017 не изменены, ни один threshold не принят, ни один M-xxx/D-xxx не изменён.

**A0.6k — Record D-018 survivorship-free research dataset**  
Записать решение PO с #16 (option (c), C1, free sources only; coverage probe перед любым snapshot build или re-run; fallback (a); (b) — позднее Gate 7 check) как D-018 в `06-DECISIONS-TEMPLATE.md` и строку в `00` §17; D-015 и D-017 не изменяются (issue #27, решение PO: #16, блокирует A0.6l #28).  
*Acceptance:* D-018 записан как ACCEPTED дословно по комментарию PO; C1 vs C2 и coverage bar явно «not decided yet»; ни один threshold не принят, статусы других D-xxx/M-xxx не изменены (D-015 остаётся OPEN).

**A0.7 — Record D-017 research data source & environment**  
Записать решение PO (G1 #5, Q1) как D-017 в `06-DECISIONS-TEMPLATE.md` и строку в `00` §17; D-015 остаётся OPEN (issue #11).  
*Acceptance:* D-017 записан как ACCEPTED со всеми обязательными caveats согласно issue #11; статусы других D-xxx/M-xxx не изменены.

## EPIC B — Product & Architecture Foundation

**B1.1 — Create V2 workspace and CI** — новая ветка/repository; V1 history preserved.  
**B1.2 — Define domain package boundaries** — pure domain; no React imports.  
**B1.3 — Define API schemas and error codes** — runtime validation.  
**B1.4 — Add Strategy Profile registry/versioning** — immutable versions.  
**B1.5 — Add append-only audit event model** — actor, timestamp, entity, before/after reference, reason.

## EPIC C — Data Foundation

**C2.1 — Instrument master** — canonical ids, symbols, exchanges, status.  
**C2.2 — Provider interface + one provider adapter** — licensing review first.  
**C2.3 — OHLCV ingestion** — Daily/Weekly/Monthly normalized bars.  
**C2.4 — Corporate actions and adjustment model** — split/dividend support.  
**C2.5 — Data freshness/quality service** — stale/missing/revised.  
**C2.6 — Historical data backfill and point-in-time snapshots** — reproducible as-of datasets.  
**C2.7 — Remove mock fallback from provider errors** — fail closed and surface error.

## EPIC D — Indicators & Market Regime

**D3.1 — SMA engine** — exact N observations; test 20/50/200.  
**D3.2 — ATR engine** — formula and smoothing versioned.  
**D3.3 — Return/RS engine** — benchmark, period and weighting profile.  
**D3.4 — Market regime domain model** — independent from stock phases.  
**D3.5 — Regime evidence and manual override** — audit event.

## EPIC E — 4PS Engine

**E4.1 — PhaseCycle model and repository** — multiple cycles per instrument.  
**E4.2 — PhaseAssessment and evidence contract** — pass/fail/unknown/manual.  
**E4.3 — Phase 1 assisted assessment** — performance range and review UI/API.  
**E4.4 — Phase 2 base tools** — bounds, duration and annotations.  
**E4.5 — Phase 3 breakout events** — watch / failed / pending confirmation.  
**E4.6 — Phase 4 confirmation rules** — only approved rule version.  
**E4.7 — Cycle reset and historical state transitions** — no destructive overwrites.  
**E4.8 — Manual review/override workflow** — reason mandatory.  
**E4.9 — Golden fixtures for all phase transitions** — verifier sign-off.

## EPIC F — Screener & Research

**F5.1 — Universe configuration** — active/delisted, exchanges and asset types.  
**F5.2 — Eligibility filter pipeline** — every exclusion has reason.  
**F5.3 — Fundamental data adapter and point-in-time snapshots**.  
**F5.4 — RS ranking profiles** — explainable weights and periods.  
**F5.5 — Real funnel metrics** — derived from actual results, never hardcoded counts.  
**F5.6 — Candidate review state / tags / notes** — separate from computed phase.

## EPIC G — Entry Setup

**G6.1 — Multi-timeframe checklist** — Monthly/Weekly/Daily.  
**G6.2 — Bull Flag assisted annotation model** — geometry evidence.  
**G6.3 — Setup review and invalidation events**.  
**G6.4 — Entry trigger preview** — reference confirming bar, expiry, gap and slippage policy.  
**G6.5 — Block entry without Phase 4** — enforce in domain/application service.

## EPIC H — Risk & Portfolio

**H7.1 — Risk preview calculator** — shares, notional, dollar risk, percentage risk.  
**H7.2 — Portfolio risk aggregation** — per leg, campaign, sector and portfolio.  
**H7.3 — PositionCampaign and PositionLeg model** — distinct lifecycle.  
**H7.4 — Add-on preview and guardrails** — winners only, approved trigger, risk caps.  
**H7.5 — Stop model interfaces** — ATR / SMA50 / support.  
**H7.6 — Stop history and alert events**.  
**H7.7 — Partial/full exit and realized P&L** — immutable journal.  
**H7.8 — Paper fills and slippage simulation**.

## EPIC I — UX/UI

**I8.1 — Design tokens and app shell refresh**.  
**I8.2 — Overview with data health and review queue**.  
**I8.3 — Screener with phase-aware filters**.  
**I8.4 — Candidate Workspace Monthly-first**.  
**I8.5 — Weekly/Daily evidence panel**.  
**I8.6 — Entry Setup review panel**.  
**I8.7 — Risk Preview confirmation flow**.  
**I8.8 — Campaign portfolio view**.  
**I8.9 — Journal timeline**.  
**I8.10 — Data Health and Settings**.  
**I8.11 — Responsive/accessibility review**.

## EPIC J — Backtest & Paper

**J9.1 — Event-driven replay engine**.  
**J9.2 — Costs, slippage and corporate action model**.  
**J9.3 — Historical universe / delisted handling**.  
**J9.4 — Walk-forward runner**.  
**J9.5 — Performance report and benchmark comparison**.  
**J9.6 — Paper portfolio isolation**.  
**J9.7 — Reproducibility and no-lookahead verification**.

## EPIC K — Release Readiness

**K10.1 — Provider licensing review**.  
**K10.2 — Security/secret handling review**.  
**K10.3 — Observability and provider health alerts**.  
**K10.4 — Backup/export/import and recovery**.  
**K10.5 — User documentation and methodology help**.  
**K10.6 — Release gate review**.

## Verifier checklist for every task

- Task ID and exact spec section referenced.
- No unapproved trading assumption introduced.
- Domain logic is not duplicated in UI.
- Data provenance and timestamps preserved.
- Tests include boundary, missing, stale and invalid input.
- Error and empty states are understandable.
- Existing V1 behavior was not silently migrated as canonical production data.
- Build, lint, test and relevant e2e scenarios pass.
- Reviewer records pass/fail and evidence.
