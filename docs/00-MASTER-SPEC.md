# Apex Investment Decision System V2 — Master Specification

**Статус:** Draft for methodology sign-off  
**Версия:** 0.1.0  
**Дата:** 30 ноября 2026  
**Язык продукта по умолчанию:** English (с закладываемой локализацией RU)  
**Тип продукта:** инвестиционная research / decision-support система; не брокер и не система автоматического исполнения ордеров  
**Исходный проект:** `vadimvvlasov/apex-investment-hub` (Lovable-connected, ветка `main`)  

---

## 0. Назначение документа и правила чтения

Этот документ задаёт целевую спецификацию Apex V2 и служит источником требований для product, design, engineering, QA и coding agents. Он не является торговой рекомендацией и не утверждает, что стратегия гарантирует прибыль.

### 0.1 Статусы требований

Каждое правило методики и продукта должно иметь один из статусов:

- **SOURCE-CONFIRMED** — прямо подтверждено опубликованными материалами автора 4PS.
- **SOURCE-PARTIAL** — идея подтверждена, но точный алгоритм/порог не опубликован или не удалось извлечь.
- **AMBIGUOUS** — источники используют разные формулировки или допускают несколько трактовок; требуется решение владельца продукта.
- **APEX-PROPOSAL** — новое продуктовое/техническое решение Apex, не приписывается оригинальной методике.
- **OUT-OF-SCOPE** — намеренно не входит в текущий релиз.

Coding agent не имеет права самостоятельно переводить SOURCE-PARTIAL или AMBIGUOUS в точные торговые правила. Для этого требуется запись решения в `DECISIONS.md` и изменение версии Strategy Profile.

### 0.2 Обязательная оговорка о первоисточниках

В задаче были предоставлены два видео:

- https://www.youtube.com/watch?v=z_C6g7Rncdk
- https://www.youtube.com/watch?v=sYS9NHEi_Ok&list=PLjrCxtESqNv-ds3mcdCrW6QZwTkCV56OZ

В рамках подготовки этой версии страницы YouTube не отдали доступный текст транскрипта. Поэтому требования к 4PS сверены с опубликованными материалами Zaheer Anwari / Sublime Trading, но перед фиксацией всех числовых порогов необходимо вручную просмотреть видео и при необходимости сверить Stock Market Blueprint. Документ честно помечает неподтверждённые пороги и алгоритмы.

### 0.3 Иерархия источников

При конфликте использовать порядок:

1. Подтверждённый владельцем продукта конспект/транскрипт предоставленных видео и Stock Market Blueprint.
2. Официальные материалы автора / Sublime Trading.
3. Зафиксированное решение владельца Apex для параметров, которые оригинальный материал не формализует.
4. Инженерные defaults — только для UI/тестирования, не как торговые рекомендации.

---

## 1. Видение продукта

**Apex V2 — система поддержки инвестиционных решений, которая проводит инвестора через полный, объяснимый и проверяемый процесс применения 4-Phase Sequence Method (4PS): от анализа рыночного режима и поиска активов до подтверждённого входа, управления кампанией, добавления к прибыльной позиции, выхода и разбора результата.**

### 1.1 Проблема

Инвестору приходится вручную собирать решение из разрозненных источников: котировок, месячных/недельных/дневных графиков, скринера, фундаментальных данных, расчёта позиции, стопов и журнала. Ошибки часто возникают не в одном индикаторе, а при нарушении порядка процесса: слишком ранний вход, пропуск подтверждения, изменение стопа без правил, добавление к убыточной позиции или неверная интерпретация устаревших данных.

### 1.2 Основная ценность

Apex должен:

- стандартизировать последовательность решений;
- показывать evidence, на котором основана каждая классификация;
- отличать подтверждённые факты от эвристик, пользовательских оценок и mock-данных;
- не позволять UI выдавать неподтверждённый setup за сигнал;
- сохранять полную историю решения и сделки;
- позволять повторить расчёт по историческим данным без look-ahead bias.

### 1.3 Принципы продукта

1. **Methodology first:** методика и domain rules важнее визуализации.
2. **Evidence before score:** всякий статус сопровождается проверяемыми данными и объяснением.
3. **No silent assumptions:** неизвестные значения остаются неизвестными, а не заменяются фиктивными.
4. **No trade without Phase 4:** по базовому long-профилю новая позиция не может быть отмечена как допустимая, если месячная 4PS-фаза не подтверждена как Phase 4.
5. **Risk before order:** до создания инвестиционной инструкции должны быть рассчитаны риск на акцию, риск кампании и риск портфеля.
6. **Human-in-the-loop:** автоматическая классификация — помощник; сомнительные случаи требуют проверки человеком.
7. **Reproducibility:** каждый результат связан с версией методики, Strategy Profile, котировками и временем расчёта.
8. **Mock is never Live:** mock-режим визуально и технически отделён от рыночных данных.
9. **No automatic brokerage execution in V2 MVP.**
10. **Long method and Short extension are separate profiles.**

---

## 2. Цели, метрики успеха и ограничения

### 2.1 Цели V2

- Реализовать явную циклическую модель Phase 1–4 на Monthly.
- Добавить многоуровневую проверку Monthly → Weekly → Daily.
- Поддержать поиск universe и отбор кандидатов с объяснением причин прохождения/отсева.
- Представить bull-flag / entry setup как отдельный проверяемый этап.
- Рассчитывать размер позиции, риск и stop plan по утверждённому Strategy Profile.
- Управлять Position Campaign, отдельными legs/add-ons, trailing stops и exit events.
- Хранить неизменяемый журнал решений и закрытых сделок.
- Обеспечить backtest и paper-trading режимы без смешения с Live data.

### 2.2 Метрики качества продукта

| Метрика | Цель / способ проверки |
|---|---|
| Reproducibility | Один и тот же input snapshot + версия правил дают одинаковый результат |
| Data provenance | 100% рыночных показателей имеют source, timestamp и статус качества |
| Phase evidence | 100% авто-классификаций имеют evidence + confidence + reasons |
| Rule traceability | 100% торговых ограничений покрыты тестами и ссылкой на Strategy Profile |
| Look-ahead safety | Ни один сигнал не использует данные позже decision timestamp |
| Audit trail | Все изменения статуса, правил, риска и позиции журналируются |
| Mock/Live separation | Mock data физически маркируются; нельзя создать Live trade intent из mock-снимка |
| UX task completion | Пользователь может пройти candidate → review → risk preview без потери контекста |

Числовые бизнес-цели (доходность, win rate, CAGR) не задаются как acceptance criteria продукта: они являются результатами тестирования стратегии, а не гарантируемыми требованиями.

### 2.3 Не входит в V2 MVP

- Автоматическая отправка ордеров брокеру.
- Копирование портфеля третьих лиц.
- Автоматическое управление капиталом без подтверждения пользователя.
- Рекомендации на основе генеративного AI без evidence и проверки.
- Полностью автоматическая классификация сложных ручных паттернов без возможности review.
- Короткие/интрадей стратегии в качестве части исходной 4PS.
- Опционы, плечо, CFD и крипто — до отдельной спецификации и отдельного risk model.

---

## 3. Методология 4PS — обязательная модель

### 3.1 Смысл четырёх фаз

| Фаза | Название | Значение | Основной результат |
|---|---|---|---|
| Phase 1 | Proven Performance | Актив ранее продемонстрировал выраженный устойчивый тренд вверх | Историческое доказательство трендового поведения |
| Phase 2 | Consolidation Base | После движения актив перешёл в продолжительную боковую консолидацию, формирующую базу | Диапазон/база для потенциального следующего тренда |
| Phase 3 | Consolidation Breakout | Цена выходит из базы; это предупреждение о возможном старте нового тренда, но ещё не подтверждённый вход | Breakout candidate; наблюдение и подготовка |
| Phase 4 | Confirmed Trend | Новый тренд подтверждён; позиция открывается, удерживается и может увеличиваться по правилам | Active trend / campaign |

После завершения Phase 4 и перехода актива в новую боковую область последовательность повторяется: завершённый Phase 4 становится доказательством предыдущей performance history, новая консолидация образует Phase 2 следующего цикла, за ней следуют Phase 3 и Phase 4. Циклы должны храниться отдельно, а не перезаписывать историю.

### 3.2 Таймфреймы и порядок анализа

**Monthly — первичная классификация 4PS.** С него начинается анализ актива. Нельзя сначала получить Daily сигнал, а затем задним числом объявить актив Phase 4.

**Weekly — подтверждение структуры:** опубликованный multi-timeframe checklist требует цену выше Weekly SMA200 и выше Weekly SMA50 для bullish profile.

**Daily — подтверждение структуры:** опубликованный checklist требует цену выше Daily SMA200, SMA50 и SMA20.

Точная семантика цены (close последнего завершённого бара, а не intraday last) должна быть закреплена в расчёте. Базовое проектное правило — использовать только завершённые бары. Исключения допускаются только отдельным явно обозначенным realtime preview, который не создаёт подтверждённый сигнал.

### 3.3 Таблица статусов доказательности правил

| Правило | Статус | Требование к V2 |
|---|---|---|
| Четыре фазы и их последовательность | SOURCE-CONFIRMED | Реализовать state model и цикл |
| Основной 4PS timeframe — Monthly | SOURCE-CONFIRMED | Обязательный Monthly workflow |
| Phase 2 — sideways consolidation base | SOURCE-CONFIRMED | Хранить диапазон и период консолидации |
| Phase 3 breakout из базы не равен немедленному входу | SOURCE-CONFIRMED | Отделить breakout watch от entry confirmation |
| Phase 4 — подтверждённый новый тренд | SOURCE-CONFIRMED | Только Phase 4 допускает long campaign |
| Weekly выше SMA50 и SMA200 | SOURCE-CONFIRMED | Проверять на закрытом Weekly bar |
| Daily выше SMA20, SMA50 и SMA200 | SOURCE-CONFIRMED | Проверять на закрытом Daily bar |
| Entry выше high breakout bar, подтверждающего Phase 4 | SOURCE-CONFIRMED | Реализовать entry trigger как отдельное событие; точные order semantics — configurable |
| Bull Flag для поиска точки входа | SOURCE-CONFIRMED / SOURCE-PARTIAL | UI + assisted review; точная геометрия требует формализации |
| Точная минимальная длительность Phase 2 | SOURCE-PARTIAL | Не зашивать 3–6 месяцев без проверки; хранить duration, threshold configurable |
| Количественное определение «smooth/strong» Phase 1 | SOURCE-PARTIAL | На старте assisted/manual labeling; thresholds только после sign-off |
| Точный алгоритм подтверждения Phase 4 | AMBIGUOUS | Зафиксировать через decision record после видео/Blueprint review |
| Long-to-Short mirrored rules | AMBIGUOUS / APEX-EXTENSION | Отдельный профиль; выключен по умолчанию |

### 3.4 Phase state machine

Допустимые статусы отдельного cycle:

- `phase1_proven_performance`
- `phase2_consolidation`
- `phase3_breakout_watch`
- `phase4_confirmed_trend`
- `cycle_completed`
- `insufficient_data`
- `manual_review_required`

Допустимые переходы:

```text
Phase 1 → Phase 2 → Phase 3 → Phase 4 → Cycle Completed
                 ↘ Phase 2 (failed breakout / breakout rejected)
Phase 4 → Phase 1 of next cycle → Phase 2 of next cycle
```

Формализация возврата из Phase 3 в Phase 2 обязательна: breakout не подтвердился, цена вернулась внутрь базы или условие подтверждения Phase 4 не наступило. Конкретный buffer / number of closes / invalidation rule — параметр Strategy Profile, не скрытая константа.

Все переходы должны иметь `event_time`, `detected_at`, source bar id, rule version, evidence, actor (`system` / `user`) и reason.

### 3.5 Phase 1 — Proven Performance

Система должна сохранять исторический отрезок тренда и evidence:

- начало / конец участка;
- % изменения цены;
- max drawdown внутри участка;
- последовательность swing highs / swing lows (если доступно);
- наклон/положение long-term averages, если включено выбранным профилем;
- относительное поведение против benchmark (дополнительное evidence, не само определение 4PS);
- комментарий аналитика и ссылки на исходные бары.

**Автоматическая классификация Phase 1 не включается в production до утверждения измеримых критериев** (например, минимальный % rise, duration, max drawdown). До этого система может предлагать диапазон и отображать статистику, но требует manual approval.

### 3.6 Phase 2 — Consolidation Base

Должно быть возможно отметить/рассчитать:

- `base_start`, `base_end`;
- `base_high`, `base_low`, `base_midpoint`;
- длительность в завершённых Monthly bars;
- ширину диапазона в процентах;
- число тестов границ (если алгоритм утверждён);
- волатильность / ATR внутри базы (информационно);
- объём (если доступен и корректен для инструмента);
- статус: candidate / accepted / invalidated.

Не фиксировать 3–6 месяцев как hard requirement без сверки оригинального материала. Пример 10-месячной базы APH и длительной базы Gold показывает, что фактическая длительность может существенно варьироваться. Порог должен быть профилем и проверяться на исторических данных.

### 3.7 Phase 3 — Breakout Watch

Breakout должен сохраняться как событие, а не как просто boolean у кандидата.

Минимальные поля:

- база, которую пробивают;
- уровень верхней границы / pivot;
- breakout bar и его OHLCV;
- close выше границы (по завершённому Monthly bar, если выбранный алгоритм требует monthly close);
- gap и breakout distance;
- volume ratio — только если объём доступен и метод требует его;
- status: detected / pending confirmation / failed / superseded.

**Важно:** опубликованная формулировка 4PS не даёт полного точного алгоритма pivot, buffer, количества закрытий и объёмного порога. Эти параметры должны оставаться configurable и отмечаться как APEX-PROPOSAL до sign-off.

### 3.8 Phase 4 — Confirmed Trend

Phase 4 подтверждается только после выполнения выбранных/утверждённых правил подтверждения. В карточке должны быть видны:

- Monthly breakout context;
- состояние Phase 3 confirmation;
- Weekly SMA50 / SMA200 checks;
- Daily SMA20 / SMA50 / SMA200 checks;
- entry pattern assessment;
- дата подтверждения;
- выбранный Strategy Profile и rule version;
- причины отказа, если хотя бы одно обязательное условие не выполнено.

Переход в Phase 4 не должен автоматически создавать реальный ордер. Он формирует `entry_candidate` / `trade_intent_preview`, который пользователь может принять после расчёта риска.

### 3.9 Отдельный tactical setup: Bull Flag

Bull Flag — setup/entry pattern и должен быть смоделирован отдельно от месячной Phase 1–4 классификации. В материалах автора он рассматривается как паттерн для выбора входа после выбора Phase 4 кандидата; некоторые формулировки также называют его Phase 3 на уровне входного паттерна. Чтобы не смешивать разные уровни терминологии, Apex использует явный тип `EntrySetup`, а не переименовывает месячные фазы.

MVP: assisted review. Пользователь отмечает pole, flag range, consolidation start/end, breakout level, breakout bar; система вычисляет derived metrics и показывает checklist. Полная автоматическая геометрическая детекция — только после получения формальных критериев и проверки precision/recall.

### 3.10 Short profile

Исходный baseline 4PS в Apex V2 — long methodology. Bear / Short можно добавить как `short_mirror_v1` только после отдельного sign-off. Отражение SMA/структуры и фаз не должно автоматически считаться эквивалентом исходной методики.

---

## 4. Рынок, universe и дополнительные фильтры

### 4.1 Market Regime

Рыночный режим — независимая ось относительно 4PS конкретной акции. Не сливать значения в одно поле.

`MarketRegimeSnapshot` должен хранить:
- benchmark instrument (например, SPX / выбранный индекс);
- regime: `bull | neutral | bear | unknown`;
- timeframe snapshots;
- индикаторы и rule version;
- source / as-of timestamps;
- confidence и причины;
- ручной override и audit log.

Система должна показывать комбинации, например: `Stock Phase 4 + Market Neutral`. Правила допуска к новым позициям определяются Risk/Market policy profile. Не предполагать, что любая Sideways классификация автоматически равна полному запрету, пока policy не утверждена. Базовый Apex conservative profile может отключать новые entries при neutral/bear, но это APEX-PROPOSAL.

### 4.2 Stock Universe & Screener

Universe должен быть конфигурируемым по:
- рынкам и биржам;
- типам инструментов;
- ликвидности / market cap;
- стране/валюте;
- active/delisted status;
- исключаемым классам (ETF, ADR, preferred, warrants и т. п.).

Существующие параметры V1 (NYSE/NASDAQ, price >= $5, ADDV >= $5m, revenue CAGR >= 20%) не являются каноническими правилами 4PS. Они переносятся как optional `FundamentalQualityProfile` / `LiquidityProfile`, с возможностью включения/выключения и версионированием.

### 4.3 Relative Strength

RS — отдельный ranking feature. Для каждого периода хранить:
- метод расчёта;
- benchmark;
- period start/end;
- adjusted total-return vs price-return choice;
- percentile/rank;
- source timestamps.

Текущая V1 формула 40/35/25 для 3M/6M/12M не переносится как неизменное правило без подтверждения. Composite weights — versioned configuration. Screener должен объяснять сортировку и давать доступ к исходным периодам.

### 4.4 Fundamental data

Хранить фактическое значение, период отчётности, валюту, единицы, дату публикации и source. Нельзя использовать квартальные/годовые данные до даты их публичного раскрытия при backtest. Отсутствие значения ≠ ноль и не должно автоматически считаться pass.

---

## 5. User journeys

### 5.1 Ежедневный процесс аналитика

1. Открыть Overview и проверить data freshness и market regime.
2. Открыть Screener и выбрать подходящий universe/profile.
3. Просмотреть кандидатов, отсортированных по заданным RS/quality fields.
4. Открыть Candidate Workspace.
5. Проверить Monthly 4PS cycle: Phase 1 → 2 → 3 → 4, evidence, base bounds, breakout history.
6. Проверить Weekly и Daily moving-average checklist.
7. Проверить entry setup / Bull Flag; отметить спорные элементы вручную.
8. Открыть Risk Preview: shares, risk per leg, campaign risk, portfolio headroom, stop plan.
9. Создать trade intent в Paper или Research mode после подтверждения.
10. Управлять campaign, add-ons, stops, exits.
11. Закрыть/частично закрыть leg, записать причину и review.

### 5.2 Важные альтернативные сценарии

- Недостаточно истории → `insufficient_data`, никакого Phase auto-pass.
- Котировка stale → disable signals and live trade intent; show warning.
- Phase 3 breakout не удержан → сохранить failed breakout, вернуть candidate to Phase 2 / manual review.
- Monthly Phase 4, но Weekly/Daily не проходят → Phase 4 status visible, entry not ready.
- Сигнал прошёл, но risk budget исчерпан → `blocked_by_risk` с пояснением.
- Mock source → только Demo/Simulation intent, не Live intent.
- Ручное исправление фазы → обязательный reason и сохранение исходной auto-assessment.

---

## 6. Целевая функциональная архитектура

### 6.1 Модули

1. **Market Data Service** — исторические и последние котировки, corporate actions, calendars, source adapters.
2. **Instrument/Universe Service** — инструменты, статусы, принадлежность к universe.
3. **Indicator Engine** — SMA, ATR, return series, volatility, volume statistics.
4. **Market Regime Engine** — benchmark regime, multi-timeframe evidence.
5. **4PS Phase Engine** — циклы и состояния Phase 1–4.
6. **Screener Engine** — eligibility filters, RS ranking, result funnel.
7. **Setup Engine** — Bull Flag / entry setup assessment.
8. **Risk Engine** — sizing, stop calculations, risk budgets, guardrails.
9. **Portfolio/Campaign Service** — campaigns, legs, add-ons, stop updates, realized/unrealized P&L.
10. **Journal & Audit Service** — append-only business events, decisions, notes, exports.
11. **Backtest/Paper Engine** — point-in-time replay and paper portfolio.
12. **Notification Service** — alerts based on domain events.

### 6.2 Принцип разделения

- UI никогда не рассчитывает торговые правила самостоятельно.
- UI вызывает typed application/service APIs.
- Domain engine не зависит от React, browser storage или выбранного data vendor.
- Provider adapters возвращают нормализованные модели и quality metadata.
- Mock data разрешены только через явно выбранный Mock provider и маркируются `environment=mock`.
- HTTP/API adapter не имеет права silently fall back на Mock при ошибке Live provider.

### 6.3 Рекомендуемая архитектура

Для V2 предлагается **modular monolith** с чёткими модулями и отдельными background jobs, а не premature microservices.

- Frontend: React + TypeScript + существующий TanStack/Vite stack может быть сохранён после ревизии.
- Backend: typed HTTP API; реализация может быть TypeScript или Python. Quant calculations должны быть чистыми, тестируемыми и независимыми от UI.
- Persistence: PostgreSQL как canonical store для instruments, data metadata, phase assessments, portfolios, journals и audit trail.
- Cache: отдельный cache для часто читаемых quotes/indicators; кэш не является источником истины.
- Worker: обновление исторических данных, расчёт индикаторов, screening, alerts, backtest jobs.
- Object storage: bulk imports, raw vendor files и backtest artifacts.

Конкретный framework/backend provider выбрать отдельным Architecture Decision Record, основываясь на доступных лицензиях, покрытии рынка, бюджете и deployment constraints.

---

## 7. Data specification — минимальные требования

### 7.1 Market bars

Для OHLCV bar хранить:
- instrument_id;
- timeframe (`1d`, `1w`, `1mo`);
- bar_start / bar_end / exchange timezone;
- open, high, low, close;
- volume (nullable для инструментов без достоверного объёма);
- adjusted values либо corporate action adjustment factor;
- currency;
- provider_id;
- fetched_at;
- source_revision / checksum;
- data_quality flags.

Не смешивать raw и adjusted series. Дивиденды, splits, symbol changes, mergers, delistings должны быть представлены либо корректно обработаны.

### 7.2 Freshness policy

Freshness зависит от exchange calendar и timeframe:
- Daily bar считается финальным после закрытия соответствующей сессии и завершения установленного provider delay.
- Weekly и Monthly signal использует только завершённый bar.
- Intraday preview маркируется provisional.
- При задержке, outage или missing bars состояние — stale/unknown, не зелёный сигнал.

Порог задержки задаётся Data Provider Profile, а не общей константой.

### 7.3 Point-in-time correctness

Для любой стратегии и backtest должны быть доступны данные в том виде, в каком они были известны на decision timestamp. Включая:
- публикацию фундаментальных отчётов;
- корпоративные действия;
- состав индексов / survivorship;
- изменения ticker/exchange;
- timestamp поступления рыночных данных.

### 7.4 Provider abstraction

Интерфейс провайдера должен поддерживать:
- search/list instruments;
- historical OHLCV;
- latest quote;
- corporate actions;
- benchmark series;
- fundamentals (если лицензия и покрытие позволяют);
- rate limit / retry / provider errors.

Условия лицензирования и право отображения/хранения данных проверяются до выбора провайдера. Скрейпинг веб-графиков не является допустимым базовым data strategy.

---

## 8. UX/UI information architecture

### 8.1 Основная навигация

1. **Overview** — market regime, data health, alerts, active campaigns, today’s review queue.
2. **Screener** — universe, filters, phase distribution, RS/quality sorting.
3. **Candidate Workspace** — полный разбор конкретного инструмента.
4. **Portfolio** — campaigns, legs, risk allocation, open stop alerts.
5. **Journal** — closed/open historical activity and review.
6. **Backtest & Paper** — strategy versions, historical runs, paper execution.
7. **Data Health** — providers, freshness, missing data, errors.
8. **Settings** — strategy profiles, risk profiles, universe, preferences.

### 8.2 Candidate Workspace — главный экран V2

Экран должен содержать фиксированную верхнюю summary row:
- ticker/name/exchange;
- price + source + as-of;
- market regime;
- current 4PS phase + confidence;
- phase cycle and status;
- data freshness.

Основные панели:

**A. Monthly 4PS** — большой chart, phase bands, cycle annotations, base bounds, breakout bars, phase timeline and evidence.

**B. Multi-timeframe** — Weekly and Daily charts/checklists; actual SMA values and last completed candle time.

**C. Entry Setup** — Bull Flag annotations, pole/flag/pivot, criteria and manual checklist.

**D. Fundamentals & RS** — optional filters; source timestamps and explanatory values.

**E. Decision Summary** — `Eligible`, `Watch`, `Blocked`, `Needs Review`; reasons, failed rules, next action.

**F. Risk Preview** — shares, position value, initial risk, stop, campaign and portfolio risk before accepting trade intent.

### 8.3 UX principles

- Не кодировать состояние только цветом: всегда текст и icon/label.
- Показывать время последнего завершённого бара и время получения данных.
- Различать `Pass`, `Fail`, `Unknown`, `Stale`, `Manual review`.
- Показывать формулу/правило по click/tooltip и ссылку на его Strategy Profile.
- Не прятать критические ошибки данных под drawer/tab.
- Сохранение формы должно иметь явный статус; риск-операции требуют confirmation summary.
- Table на mobile заменяется stacked cards либо горизонтально скроллируемым table с доступными action controls.
- Chart controls: Monthly / Weekly / Daily; не допускается default Daily при первом просмотре 4PS кандидата.
- История phase transitions и campaign legs должна быть доступна без потери контекста.

### 8.4 Визуальный стиль

Сохранить текущие удачные design tokens и финансовую сдержанность V1 как отправную точку, но привести chart palette, overlays, legends и состояния к единой системе. Светлая/тёмная тема — поддерживаемая настройка. Никакие сигналы не должны зависеть только от красного/зелёного цвета.

---

## 9. Risk, entries, campaign and exits

### 9.1 Strategy Profile

Все торговые параметры находятся в версионируемом `StrategyProfile`, например:
- methodology version;
- instrument universe;
- 4PS criteria version;
- timeframe checklist;
- entry trigger rule;
- initial stop model;
- trailing stop model;
- risk-per-leg;
- max per-campaign risk;
- portfolio risk cap;
- add-on policy;
- market regime restrictions.

Параметры нельзя менять задним числом для уже созданных trade intents / positions: каждая запись ссылается на immutable version.

### 9.2 Position sizing

Формула базового fixed-risk расчёта:

`shares = floor(allowed_dollar_risk / abs(entry_price - stop_price))`

Учитывать:
- lot size / fractional shares policy;
- currency conversion;
- estimated fees and slippage buffer;
- gap risk disclosure (stop не гарантирует цену исполнения);
- max position notional;
- single-name / sector / portfolio exposure limits;
- open risk and campaign risk;
- short borrow costs / availability только в отдельном Short profile.

Не считать риск равным нулю только потому, что stop выше/ниже entry и позиция показывает lock-in profit: учитывать gap, slippage, commissions и фактическую execution history. `profit_locked` — отображаемая оценка, а не гарантия.

### 9.3 Source-based risk values — требуют версии профиля

В опубликованном risk framework автора встречается риск на позицию 0.5–2%, риск на день 2–6%, risk allocation 10–20%; в подробном описании compounding приводится пример добавления новой позиции с 1% риска и ограничения совокупного риска по одному активу. Это разные уровни / примеры и не должны быть сжаты до одного универсального значения.

В Apex хранить отдельно:
- `risk_per_leg_pct`;
- `max_campaign_risk_pct`;
- `max_portfolio_open_risk_pct`;
- `daily_loss_limit_pct` (если применимо);
- `max_single_name_exposure_pct`.

До methodology sign-off risk profile не активировать для Live trade intents.

### 9.4 Stop models

Источники описывают ATR-based initial/trailing stop; в материалах Sublime встречается формула `ATR(5) × multiplier`, с примерами множителя 2–4. Другие материалы описывают выход/удержание через breach Daily SMA50 и key support. Это разные допустимые exit models, а не одна формула.

Система должна реализовать как минимум интерфейсы:
- `ATR_MULTIPLE`;
- `DAILY_SMA_BREACH`;
- `STRUCTURE_SUPPORT` (manual/assisted);
- возможность комбинированного profile только после утверждения.

Период ATR, timeframe, multiplier, price basis (close/intraday), update cadence и fill simulation — параметры версии. Значение ATR(5) × 4 можно предложить как source-referenced preset для review, не как default live rule без подтверждения.

### 9.5 Compounding / add-ons

Add-on — отдельный leg внутри `PositionCampaign`, со своей датой/ценой/количеством/stop/risk, но общей campaign identity.

Правила:
- add-on допускается только к открытой прибыльной campaign;
- новый leg требует новый подтверждённый setup / breakout trigger;
- запрещено увеличивать позицию ради усреднения убыточного leg;
- риск нового leg рассчитывается отдельно;
- campaign risk пересчитывается до подтверждения add-on;
- предыдущие legs могут снижать риск/переносить stop к entry только по утверждённому rule profile;
- журналировать каждое изменение stop и основание;
- не считать unrealized profit гарантированным покрытием риска.

### 9.6 Exit events

Поддержать:
- stop triggered;
- Daily SMA50 exit;
- structure/support exit;
- manual exit;
- partial close;
- phase/cycle invalidation;
- data-driven forced review (например stale data) — не автоматическое закрытие.

В V2 MVP приложение формирует exit recommendation/alert, но не отправляет брокерские ордера.

---

## 10. Основные Domain Models

Ниже — концептуальные контракты. Инженерная реализация может уточнять поля, но не должна терять семантику.

### 10.1 Instrument

- `id`, `symbol`, `name`, `asset_type`, `exchange`, `currency`, `country`
- `is_active`, `listing_date`, `delisting_date`
- `sector`, `industry`, `identifiers`

### 10.2 MarketDataBar

- `instrument_id`, `timeframe`, `bar_start`, `bar_end`
- `open`, `high`, `low`, `close`, `volume?`
- `adjustment_mode`, `provider_id`, `fetched_at`, `quality_status`

### 10.3 IndicatorSnapshot

- `instrument_id`, `timeframe`, `as_of_bar`
- `sma20?`, `sma50?`, `sma200?`, `atr?`, `atr_period?`
- calculation version, input bar range, quality state

### 10.4 PhaseCycle

- `id`, `instrument_id`, `cycle_number`
- `started_at`, `completed_at?`, `current_phase`
- `status`, `methodology_version`, `strategy_profile_version`

### 10.5 PhaseAssessment

- `id`, `cycle_id`, `phase`, `assessment_status`
- `start_bar`, `end_bar`, `base_high?`, `base_low?`, `pivot?`
- `confidence?`, `evidence[]`, `failed_rules[]`, `unknown_rules[]`
- `assessed_at`, `decision_bar_time`, `actor`, `manual_override_reason?`

### 10.6 EntrySetup

- `id`, `instrument_id`, `cycle_id`, `setup_type`
- `status`, `timeframe`, `pole_start?`, `pole_end?`, `flag_start?`, `flag_end?`
- `pivot`, `breakout_bar?`, `trigger_price?`, `invalidated_at?`
- evidence, reviewer, rule version

### 10.7 TradeIntent

- `id`, `instrument_id`, `setup_id`, `campaign_id?`
- `direction`, `entry_trigger`, `stop_plan`, `sizing_preview`
- `status: draft | eligible | blocked | approved | expired | cancelled | paper_filled`
- `data_snapshot_id`, `strategy_profile_version`, `created_by`, timestamps

### 10.8 PositionCampaign / PositionLeg

Campaign:
- `id`, `instrument_id`, `direction`, `status`
- `opened_at`, `closed_at?`, `strategy_profile_version`
- `aggregate_shares`, `weighted_average_entry`, `campaign_risk`, `realized_pnl`, `unrealized_pnl`

Leg:
- `id`, `campaign_id`, `trade_intent_id?`
- `entry_time`, `entry_price`, `shares`, `initial_stop`, `current_stop`
- `risk_at_entry`, `status`, `exit events`

### 10.9 JournalEvent / AuditEvent

Append-only events for phase changes, overrides, setup creation, approval, simulated fill, stop changes, add-ons, partial/full exits, notes and exports. Corrections create compensating events, not destructive edits.

---

## 11. API / application service boundaries

Примерный typed API (названия могут быть уточнены):

- `GET /instruments`, `GET /instruments/{id}`
- `GET /market-data/{instrumentId}?timeframe=1mo&from=...&to=...`
- `GET /instruments/{id}/analysis`
- `POST /phase-assessments/{id}/review`
- `POST /phase-cycles/{id}/recalculate`
- `GET /screener?universeId=...&strategyProfileId=...`
- `POST /entry-setups`, `POST /entry-setups/{id}/review`
- `POST /trade-intents/preview`, `POST /trade-intents/{id}/approve`
- `GET /portfolio/campaigns`, `POST /campaigns/{id}/add-on-preview`
- `POST /campaigns/{id}/legs`, `POST /legs/{id}/stop-update-preview`
- `POST /legs/{id}/close-preview`, `POST /legs/{id}/close-paper`
- `GET /journal/events`, `GET /data-health`
- `POST /backtests`, `GET /backtests/{id}`

API должен возвращать typed error codes: `INSUFFICIENT_HISTORY`, `STALE_DATA`, `UNSUPPORTED_INSTRUMENT`, `RULE_NOT_APPROVED`, `PHASE_NOT_CONFIRMED`, `TIMEFRAME_MISMATCH`, `RISK_LIMIT_EXCEEDED`, `MOCK_DATA_NOT_ALLOWED`, `PROVIDER_UNAVAILABLE`.

---

## 12. Backtesting, paper trading and validation

### 12.1 Backtest engine

- event-driven, point-in-time;
- сигнал рассчитывается только после завершения бара;
- исполнение не может происходить по цене, уже известной только после сигнала;
- configurable entry fill (next open / stop trigger / close-based) и slippage;
- commissions, spread, corporate actions;
- delisted securities / survivorship bias treatment;
- universe membership as-of date;
- fundamental data publication timestamps;
- strategy profile version locked per run.

### 12.2 Метрики

CAGR, total return, max drawdown, volatility, Sharpe/Sortino (с раскрытыми assumptions), expectancy, profit factor, win/loss distribution, exposure, turnover, holding period, campaign/leg contribution, MAE/MFE, stop slippage, benchmark-relative results.

Нельзя оптимизировать слишком много параметров на одном периоде и считать результат доказательством edge. Нужны train/validation/test windows и walk-forward runs.

### 12.3 Golden fixtures

- вручную размеченные месячные графики для каждого перехода Phase 1–4;
- примеры failed breakout / Phase 3 → Phase 2;
- примеры stale/missing history;
- тесты exact bar timestamps и no-lookahead;
- Bull Flag fixtures: positive, negative, borderline;
- corporate action / split / delisting fixtures;
- portfolio add-on and stop move fixtures.

Исторические реальные примеры (например, APH) можно включать только после загрузки корректных исторических данных и документирования date-as-of. Не генерировать фиктивные ожидаемые цены.

### 12.4 Paper trading

Paper mode использует реальные market data, но simulated order fills. В UI обязательно показывать `PAPER`. Mock mode и Paper mode — разные режимы.

---

## 13. Non-functional requirements

- Type safety at boundaries; runtime schema validation for provider/API payloads.
- All date/time values timezone-aware; exchange session calendar respected.
- Decimal-safe money / share calculations; explicit rounding rules.
- Observability: structured logs, trace ids, error categories, provider health.
- Idempotent scheduled jobs and retry-safe mutations.
- Database migrations and backward-compatible API versioning.
- Export/import with schema version and provenance.
- Accessibility: keyboard navigation, labels, contrast, screen-reader status.
- Responsive desktop/tablet/mobile layouts.
- Security: authentication before multi-user cloud deployment, authorization, encrypted secrets, no provider API keys in browser bundle.
- Data licensing, retention and redistribution checked per provider.
- No destructive portfolio operations without confirmation and audit event.

### 13.1 Operational modes

- `MOCK`: synthetic fixtures only; visually marked; cannot create live intents.
- `RESEARCH`: real/historical data, research analysis, no simulated or live execution.
- `PAPER`: real market data + simulated execution; independent ledger.
- `LIVE_DATA`: latest market data; creates approved trade intents only, no broker execution in MVP.

Mode must be visible persistently in header and stored per workspace/session, not inferred from whether provider failed.

---

## 14. Migration from Apex V1

### 14.1 Preserve

- React/TypeScript/TanStack/Vite foundation after dependency and build review.
- Current design tokens and reusable shadcn/Radix components.
- Service-layer boundary concept.
- Chart component patterns after timezone, dark theme and data semantics audit.
- CSV/JSON export helpers after schema updates.
- Position-sizing pure calculation after decimal/risk-model review.

### 14.2 Rebuild / replace

- Domain model: replace screening stages confused with 4PS phases.
- Data mock: remove fake prices from any production path.
- OHLCV/indicators: fix SMA calculation and data depth; add Monthly.
- Screener: remove hardcoded funnel counts and unversioned static assumptions.
- Candidate drawer: replace with Candidate Workspace.
- Portfolio model: campaign + legs + events instead of one flat position row.
- Stop/alert logic: strategy-profile-driven and directional validation.

### 14.3 Migration strategy

- Keep V1 branch/repository intact as prototype.
- Build V2 on new `v2` branch or new repository; do not rewrite Lovable-connected published history.
- Migrate only validated components and design primitives.
- Existing mock localStorage data is not production data. Provide explicit export for user notes/watchlist if needed; do not silently import synthetic bars or mock positions into V2.

---

## 15. Delivery EPICs and gates

| EPIC | Scope | Exit gate |
|---|---|---|
| A — Methodology Freeze | Video/Blueprint review, decisions, phase & risk rulebook | Every MUST rule has source/status and owner approval |
| B — Product & Architecture Foundation | Domain boundaries, strategy versioning, API contracts | Architecture ADRs accepted; no UI-owned trading logic |
| C — Data Foundation | Providers, instruments, bars, corporate actions, freshness | Historical and point-in-time tests pass |
| D — Indicator & Regime Engine | SMA/ATR/benchmark/timeframe snapshots | Reference calculations and edge cases pass |
| E — 4PS Phase Engine | Phase cycles, evidence, transitions, overrides | Golden fixtures pass; no auto-classification of unresolved rules |
| F — Screener & RS | Universe, optional fundamentals, liquidity, RS | Funnel counts derived from actual records; explanations present |
| G — Entry Setup | Bull Flag assisted review, trigger and invalidation | Setup evidence and false-breakout tests pass |
| H — Risk & Campaign | sizing, stops, campaigns, add-ons, exits | Risk guardrails enforced in service layer |
| I — UX/UI | Overview, screener, workspace, portfolio, journal | End-to-end user workflows and accessibility checks pass |
| J — Backtest & Paper | Event replay, costs, reporting, paper ledger | No-lookahead and repeatability checks pass |
| K — Release Readiness | data licensing, monitoring, docs, security | Release checklist approved; no critical P0s |

### 15.1 Dependency sequence

`A → B → C → D → E → F → G → H → I → J → K`

UI wireframes and visual design can progress in parallel after B, but functional signal presentation must consume approved domain contracts. Do not implement entry logic before methodology decisions in A.

---

## 16. Definition of Ready / Definition of Done

### Definition of Ready

A task is Ready only when:
- user/business outcome is clear;
- inputs, outputs and error states are specified;
- methodology status is identified;
- design/API dependency is known;
- acceptance criteria are testable;
- data requirements and source timestamp are defined.

### Definition of Done

A task is Done only when:
- implementation matches specification;
- unit tests cover normal, boundary, missing and invalid cases;
- integration/contract tests are updated;
- no trading rule is implemented only in UI;
- errors are explicit and user-safe;
- docs and changelog updated;
- verifier independently checks code, tests and acceptance criteria;
- no unapproved methodology assumptions introduced.

### Release gate

No Live-data trade-intent workflow until methodology rules, data freshness, risk engine, audit journal and no-lookahead tests pass. No brokerage execution in V2 MVP.

---

## 17. Open decisions — sign-off required

| ID | Decision | Current position | Needed from product owner |
|---|---|---|---|
| D-001 | Exact Phase 1 definition | Assisted/manual in first release | Minimum performance, duration, drawdown? — ACCEPTED for research pr-0.8 baseline only (option A), see `06-DECISIONS-TEMPLATE.md` D-001 (v2). Not decided: `p1_move` / `p1_dur`. |
| D-002 | Phase 2 base duration and range | Configurable; not hardcoded | Exact duration/width/shape rules from video/Blueprint — ACCEPTED for research pr-0.8 baseline only (option A), see `06-DECISIONS-TEMPLATE.md` D-002 (v2). Not decided: width, touches. |
| D-003 | Monthly breakout confirmation | Phase 3 watch only | Close above base? buffer? one or multiple closes? volume? — ACCEPTED for research pr-0.8 baseline only (option A), see `06-DECISIONS-TEMPLATE.md` D-003 (v2). Not decided: none. |
| D-004 | Phase 4 confirmation | Separate from initial breakout | Exact confirmation event and whether bull flag precedes/defines it — ACCEPTED for research pr-0.8 baseline only (option A), see `06-DECISIONS-TEMPLATE.md` D-004 (v2). Not decided: none. |
| D-005 | Bull Flag criteria | Assisted review in MVP | Pole, retracement, duration, volume, pivot rules — ACCEPTED for research pr-0.8 baseline only (option A), see `06-DECISIONS-TEMPLATE.md` D-005 (v2). Not decided: `pole_*` / `retr` / `flag_*`. |
| D-006 | Moving average data basis | Completed bars; adjusted close decision needed | SMA based on adjusted or unadjusted close? — ACCEPTED for research pr-0.8 baseline only (option A), see `06-DECISIONS-TEMPLATE.md` D-006 (v2). Not decided: none. |
| D-007 | Entry trigger | Above high of Phase-4-confirming breakout bar | Stop order / next bar / close / expiry / gap rule? — ACCEPTED for research pr-0.8 baseline only (option A), see `06-DECISIONS-TEMPLATE.md` D-007 (v2). Not decided: tick offset. |
| D-008 | Initial stop | ATR model supported by source | ATR period, timeframe, multiplier, reference price — ACCEPTED for research pr-0.8 baseline only (option A), see `06-DECISIONS-TEMPLATE.md` D-008 (v2). Not decided: ATR smoothing method. |
| D-009 | Trend exit | ATR, Daily SMA50, support are distinct options | Primary model and exception hierarchy — ACCEPTED for research pr-0.8 baseline only (option A), see `06-DECISIONS-TEMPLATE.md` D-009 (v2). Not decided: support-level exit. |
| D-010 | Add-on sizing | Separate leg, risk budgeted | Per leg 1%? per campaign cap? when previous stop moves to BE? — ACCEPTED for research pr-0.8 baseline only (option A), see `06-DECISIONS-TEMPLATE.md` D-010 (v2). Not decided: per-campaign cap. |
| D-011 | Portfolio/day risk caps | Store separately | Choose risk-per-leg, campaign, total and daily caps — ACCEPTED for research pr-0.8 baseline only (option A), see `06-DECISIONS-TEMPLATE.md` D-011 (v2). Not decided: daily cap, per-campaign cap. |
| D-012 | Market regime restriction | Independent of stock phase | Is neutral/sideways hard no-entry? how bear markets handled? — ACCEPTED for research pr-0.8 baseline only (option A), see `06-DECISIONS-TEMPLATE.md` D-012 (v2). Not decided: R30 (decided in #40). |
| D-013 | Short strategy | Separate optional extension | Whether to build and validate mirrored 4PS — OPEN (deferred) for research pr-0.8 baseline only (option A), see `06-DECISIONS-TEMPLATE.md` D-013 (v2). Not decided: Short scope (deferred). |
| D-014 | Fundamental filters | Optional profiles, not 4PS definition | Which fundamental rules are mandatory for Apex universe? — OPEN (deferred) for research pr-0.8 baseline only (option A), see `06-DECISIONS-TEMPLATE.md` D-014 (v2). Not decided: fundamental rules (deferred). |
| D-015 | Market data vendor | Abstracted provider | Markets, budget, terms, historical depth, real-time needs |
| D-016 | Multi-user cloud | Not assumed for MVP | Single-user local-first or authenticated hosted product? |
| D-017 | Research data source & environment | ACCEPTED — see `06-DECISIONS-TEMPLATE.md` (local `research/` uv sandbox, yfinance or similar free data; research-only) | — (decided 2026-11-30) |
| D-018 | Survivorship-free research dataset | ACCEPTED — see `06-DECISIONS-TEMPLATE.md` (option (c), C1, free sources only; research-only; coverage probe first) | C1 vs C2 and coverage bar: PO, after the A0.6l coverage report (decided 2026-12-09) |

Summary only. The canonical journal is `06-DECISIONS-TEMPLATE.md` (the `DECISIONS.md` referred to in this document); IDs here and there are identical.

A decision is closed only when its answer, rationale, source, owner and effective strategy version are written into `06-DECISIONS-TEMPLATE.md`.

---

## 18. Acceptance criteria for V2 MVP

V2 MVP can be called methodologically coherent only if all are true:

1. Monthly is the primary 4PS review timeframe.
2. Phase 1–4 are explicitly represented and can form multiple cycles.
3. Phase 3 breakout is not silently treated as Phase 4 or as an entry.
4. Phase 4 decision includes traceable Monthly evidence and completed Weekly/Daily checklist.
5. All moving averages use correct periods and sufficient bars.
6. Data source, freshness, adjustment status and timestamps are visible.
7. Unknown/missing/stale values cannot silently pass mandatory checks.
8. Bull Flag is a distinct setup assessment with evidence and manual review.
9. Risk sizing and all risk caps are calculated and enforced by service/domain layer.
10. Position campaigns support multiple legs and add-ons without deleting history.
11. Exit logic is versioned and explainable.
12. Backtests are point-in-time and protect against look-ahead/survivorship bias as far as data allows.
13. Mock, Research, Paper and Live Data modes are distinct and visible.
14. Every manual override and portfolio mutation is journaled.
15. Critical paths have unit, integration and end-to-end coverage.

---

## 19. Reference material

### User-provided videos

- https://www.youtube.com/watch?v=z_C6g7Rncdk
- https://www.youtube.com/watch?v=sYS9NHEi_Ok&list=PLjrCxtESqNv-ds3mcdCrW6QZwTkCV56OZ

### Public methodology references used for this draft

- Zaheer Anwari, *The Risk Management Rules Behind My 30% Annual Stock Market Returns*: https://sublimetrading.substack.com/p/the-risk-management-rules-behind
- Zaheer Anwari, *How I Turn 80% Stock Gains Into Long-Term Wealth*: https://sublimetrading.substack.com/p/how-i-turn-80-stock-gains-into-long
- Zaheer Anwari, *I Find Stocks That Climb Over 80% In 12 Months Using A Little-Known Chart Pattern*: https://sublimetrading.substack.com/p/i-find-stocks-that-climb-over-80
- Sublime Trading, *How To Buy Stocks In 5 Simple Steps* (ATR-based stop explanation): https://sublimetrading.io/how-to-buy-stocks-in-5-simple-steps/
- Zaheer Anwari public explanation of the 4PS sequence and phase reset: https://www.linkedin.com/posts/zaheeranwari_cocoa-is-back-on-the-radar-broken-out-from-activity-7275843338732277760-Hxtt

### Source notes

The public materials support the overall phase sequence, Monthly-first analysis, Weekly/Daily moving-average checklist, breakout caution, entry above the high of the bar confirming Phase 4, ATR-based stop examples, risk-allocation concepts and compounding. They do not fully specify a deterministic algorithm for every phase boundary, every Bull Flag geometry parameter or every exception. Those remain open decisions rather than invented requirements.

---

**End of Master Specification.**  
**Next required artifact:** `DECISIONS.md` populated from the two videos / Stock Market Blueprint, then methodology sign-off before coding EPIC C–H.
