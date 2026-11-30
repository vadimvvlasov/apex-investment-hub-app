# Apex V2 — руководство по работе в Claude Code

**Версия:** 1.0  
**Назначение:** пошагово применить комплект спецификаций Apex V2 в Claude Code, не превращая задачу в один большой непрозрачный запрос на генерацию приложения.

> **Процесс разработки теперь задан в [`process.md`](process.md)** (Graph Engineering: PM → PO → Engineer → QA → PO merge, роли в [`team/`](team/), шаблон задачи [`task-template.md`](task-template.md)).
> Разделы 1 и 4–6 ниже — исторический ручной вариант; при расхождении действует `process.md`.
> Промпты 5–7 перенесены в роли `team/software-engineer.md` и `team/qa-engineer.md`. Актуальны: §2–3 (подготовка), §7 (порядок EPIC), §8 (запреты).

---

## 1. Рекомендуемый способ работы

Для разработки используйте **Claude Code** — через Claude Desktop → вкладка Code или через терминал. Обычный чат claude.ai подходит для обсуждения требований, но для работы с репозиторием, Git, тестами и файлами удобнее Claude Code.

Рекомендуемый цикл:

1. Architect / Researcher — изучает спецификацию, исходные материалы и код; ничего не меняет.
2. Product owner — принимает решения по неоднозначным правилам.
3. Implementer — выполняет одну небольшую задачу backlog.
4. Verifier — в отдельной сессии проверяет результат по спецификации и тестам.
5. После подтверждения — commit и переход к следующей задаче.

Не просите Claude «реализовать весь Apex V2». Работайте по одному EPIC, а внутри EPIC — по одному Task ID.

## 2. Подготовка отдельного V2-репозитория

Рекомендуется создать новый GitHub repository, например `apex-investment-hub-v2`. Старый `apex-investment-hub` оставить нетронутым как V1/reference. Не переписывайте историю старого репозитория и не разрабатывайте V2 в Lovable-connected `main`.

Пример для Linux:

```bash
# 1. Создайте новый пустой репозиторий на GitHub: apex-investment-hub-v2
# 2. Клонируйте новый репозиторий
mkdir -p ~/work/apex
cd ~/work/apex
git clone https://github.com/<YOUR_GITHUB_USER>/apex-investment-hub-v2.git
cd apex-investment-hub-v2

# 3. Сохраните V1 рядом как read-only reference
git clone https://github.com/vadimvvlasov/apex-investment-hub.git ../apex-investment-hub-v1

# 4. Добавьте спецификацию
mkdir -p docs/spec
# Распакуйте apex-v2-specification-pack.zip во временную папку,
# затем скопируйте все Markdown-файлы в docs/spec/.

# 5. Первый commit — только спецификация
 git add docs/spec
 git commit -m "docs: add Apex V2 specification pack"
```

Замените `<YOUR_GITHUB_USER>` на свой GitHub login. Если новый репозиторий создан не пустым, адаптируйте шаг clone/init. Не переносите автоматически весь V1-код в V2: его нужно использовать как справочник, выборочно переиспользуя проверенные компоненты.

### Установка Claude Code на Linux

```bash
curl -fsSL https://claude.ai/install.sh | bash
claude --version
```

Перейдите в корень V2-репозитория и запустите:

```bash
cd ~/work/apex/apex-investment-hub-v2
claude
```

В Claude Desktop можно вместо этого открыть вкладку **Code** и выбрать локальный репозиторий. Точные элементы интерфейса могут отличаться в зависимости от версии клиента.

## 3. Настройка проекта: `CLAUDE.md`

Положите файл `CLAUDE.md` из этого пакета в корень V2-репозитория. Это постоянные рабочие правила для Claude Code. Держите его компактным: подробные требования уже находятся в `docs/spec/`.

В начале первой сессии выполните `/init`, посмотрите предложенный файл и объедините полезные сведения с подготовленным `CLAUDE.md`. Не допускайте, чтобы `/init` удалил или ослабил ограничения Apex V2.

Рекомендуемые режимы:

- **Plan / read-only** — исследование, аудит и подготовка плана.
- **Manual approval** — основной режим реализации: проверяйте команды и изменения.
- **Accept edits** — допустим для ограниченной серии уже согласованных файловых правок, но команды всё равно проверяйте.

Не включайте режим полного обхода подтверждений / `dangerously-skip-permissions` для этого проекта. Не добавляйте широкие allow-rules для shell-команд, Git push, удаления файлов и секретов.

Полезные команды Claude Code:

- `/init` — создать/обновить стартовый `CLAUDE.md`.
- `/plan` или переключение через `Shift+Tab` — перейти к планированию.
- `/permissions` — посмотреть и изменить разрешения.
- `/clear` — начать чистую сессию для следующей независимой задачи.
- `/doctor` — проверить установку и конфигурацию, если команда доступна в вашей версии.

## 4. Последовательность запуска проекта

### Шаг 1. Проверка комплекта спецификаций — без изменений кода

Откройте Claude Code из корня V2-репозитория, включите Plan mode и отправьте **Промпт 1**.

Цель: убедиться, что Claude прочитал все документы, понял зависимости и нашёл противоречия. На этом шаге он не должен создавать приложение.

### Шаг 2. Проверка первоисточников 4PS — EPIC A0.1

Отправьте **Промпт 2**. Передайте Claude ссылки на исходные два видео и Stock Market Blueprint (PDF/файл/ссылка, если есть). Попросите зафиксировать временные отметки, названия разделов и расхождения.

Если Claude не может получить транскрипт видео или открыть Blueprint, он должен явно сообщить об этом. Не принимайте пересказ без проверяемой ссылки на источник за подтверждение правила.

Исходные видео:

- https://www.youtube.com/watch?v=z_C6g7Rncdk
- https://www.youtube.com/watch?v=sYS9NHEi_Ok&list=PLjrCxtESqNv-ds3mcdCrW6QZwTkCV56OZ

### Шаг 3. Закрытие методологических решений — EPIC A0.2–A0.5

Отправьте **Промпт 3**. Claude должен подготовить таблицу D-001…D-016, варианты решения, источники, последствия и вопросы к владельцу продукта.

Не разрешайте Claude самостоятельно выбирать числовые пороги только потому, что они удобны для реализации. Пока владелец продукта не утвердил параметры, они остаются `OPEN` / `AMBIGUOUS`, а автосигнализация по ним не включается.

В первую очередь утвердите:

- Phase 1–4 measurable criteria;
- Phase 3 breakout и Phase 4 confirmation;
- Bull Flag criteria;
- entry trigger и gap/expiry rules;
- stop/exit hierarchy и risk budget;
- market regime policy;
- data provider, историю и лицензию.

После вашего решения Claude обновляет `06-DECISIONS-TEMPLATE.md` и `01-METHODOLOGY-RULEBOOK.md`, но не меняет статус `ACCEPTED` без явного подтверждения владельца продукта.

### Шаг 4. Архитектурный план — EPIC B

Отправьте **Промпт 4**. Сначала попросите представить план, структуру модулей, минимальный стек, CI, API-контракты и модель хранения. Не просите генерировать весь frontend.

После проверки плана разрешите только задачу B1.1, затем B1.2 и т. д. Каждая задача — отдельный implementation turn и отдельный verifier turn.

### Шаг 5. Реализация одной задачи

Для каждой задачи backlog используйте шаблон **Промпт 5**. Подставьте Task ID, точные acceptance criteria и разрешённые файлы/модули. Сначала Claude должен изучить задачу и план; после вашего согласия — реализовать.

### Шаг 6. Независимая проверка

В новой сессии Claude Code отправьте **Промпт 6**. Укажите Task ID и диапазон изменений (`git diff`). Verifier не должен править код. Он должен вернуть PASS / FAIL, доказательства и список дефектов.

Если FAIL — вернитесь к implementer с конкретными замечаниями, затем повторите независимую проверку.

### Шаг 7. Commit и следующий Task ID

После PASS попросите Claude показать `git status`, diff summary и команды тестирования. Просмотрите изменения. Затем сделайте commit. Не объединяйте несколько несвязанных задач одним большим commit.

### Шаг 8. Завершение EPIC

После всех задач EPIC используйте **Промпт 7** для ревью всего EPIC. Только после прохождения acceptance criteria и release gates переходите к следующему EPIC.

## 5. Готовые промпты

### Промпт 1 — первичная проверка спецификации и репозитория

```text
Ты выступаешь как Principal Product Architect и Staff Engineer проекта Apex V2.

Контекст:
- docs/spec/ — утверждаемый комплект спецификаций Apex V2.
- ../apex-investment-hub-v1/ — старый V1 repository, доступен только как reference.
- Этот V2 repository предназначен для новой реализации.

Сначала внимательно прочитай:
1. docs/spec/README.md
2. 00-MASTER-SPEC.md
3. 01-METHODOLOGY-RULEBOOK.md
4. 02-ARCHITECTURE-AND-DATA.md
5. 03-UX-UI-SPEC.md
6. 04-VALIDATION-AND-TESTING.md
7. 05-IMPLEMENTATION-BACKLOG.md
8. 06-DECISIONS-TEMPLATE.md

Задача:
1. Кратко изложи продуктовую концепцию Apex V2.
2. Построй traceability matrix: требования → документ/раздел → EPIC/Task ID → тест/acceptance criterion.
3. Найди противоречия, пробелы, дублирование и неявные предположения между документами.
4. Отдельно перечисли все открытые методологические решения.
5. Оцени, что из V1 можно переиспользовать, что нужно перепроектировать, а что нельзя переносить.
6. Предложи точный порядок первых 10 задач с зависимостями.

ОГРАНИЧЕНИЯ:
- Только read-only исследование. Не создавай и не редактируй файлы.
- Не пиши код и не устанавливай зависимости.
- Не превращай APEX-PROPOSAL или AMBIGUOUS в SOURCE-CONFIRMED.
- Не выдумывай правила 4PS, метрики, результаты backtest или свойства data provider.
- Указывай точные файлы и разделы, на которых основан каждый вывод.

В конце выдай:
A. Executive summary.
B. Critical gaps / blockers.
C. Traceability matrix.
D. Открытые решения, которые должен принять Product Owner.
E. Рекомендацию: готов ли проект к EPIC A или что необходимо исправить сначала.
```

### Промпт 2 — исследование первоисточников 4PS (A0.1)

```text
Выполни только EPIC A0.1 — Extract source rules. Ничего не реализуй в коде.

Основные источники:
1. https://www.youtube.com/watch?v=z_C6g7Rncdk
2. https://www.youtube.com/watch?v=sYS9NHEi_Ok&list=PLjrCxtESqNv-ds3mcdCrW6QZwTkCV56OZ
3. Stock Market Blueprint, который я приложу отдельно.
4. Публичные материалы автора 4PS, если они прямо относятся к этим правилам.

Для каждого утверждения зафиксируй:
- Rule ID;
- формулировку своими словами;
- источник и точную временную отметку (для видео) или страницу/раздел (для документа);
- статус SOURCE-CONFIRMED / SOURCE-PARTIAL / AMBIGUOUS / APEX-PROPOSAL;
- является ли это обязательным правилом или примером;
- какие параметры остаются неизвестными;
- потенциальное влияние на доменную модель и тесты.

Обязательно проверь отдельно:
- Phase 1, Phase 2, Phase 3, Phase 4;
- цикличность фаз;
- Monthly / Weekly / Daily sequence;
- Bull Flag;
- подтверждение входа;
- ATR stop, Daily SMA50 exit и прочие exit rules;
- compounding / add-ons;
- sizing и risk limits;
- long vs short.

Если YouTube transcript недоступен, не имитируй просмотр. Укажи недоступный источник и запроси transcript/captions. Не называй правило подтверждённым, пока не можешь сослаться на первоисточник.

Результат запиши в docs/spec/source-research/ с индексом источников и таблицей расхождений. Обновлять Methodology Rulebook пока не нужно. Покажи diff и список вопросов Product Owner.
```

### Промпт 3 — журнал решений D-001…D-016

```text
Работаем над EPIC A0.2–A0.5. Используй source-research и 06-DECISIONS-TEMPLATE.md.

Подготовь decision workshop для D-001…D-016. По каждому решению:
1. Что именно нужно определить.
2. Что подтверждено первоисточниками.
3. Что не подтверждено или неоднозначно.
4. 2–3 возможных варианта.
5. Твой рекомендуемый вариант, явно помеченный APEX-PROPOSAL.
6. Влияние на данные, domain model, UI, risk и testing.
7. Какие golden fixtures нужны.

Не принимай решение за Product Owner. Не меняй OPEN на ACCEPTED.

Сначала выдай короткий decision brief и вопросы, сгруппированные по зависимостям. Не редактируй документы, пока я не отвечу. После моих ответов внеси решения в журнал, сохраняя историю superseded decisions.
```

### Промпт 4 — план архитектуры V2 (EPIC B)

```text
Переходим к EPIC B — Product & Architecture Foundation.

Используй только решения со статусом ACCEPTED и спецификации docs/spec/. Не начинай data ingestion, 4PS auto-classification или trading workflow, пока их зависимости не закрыты.

Сначала подготовь архитектурный план без реализации:
- modular monolith boundaries;
- framework-independent domain packages;
- application services и typed API contracts;
- persistence / migrations strategy;
- provider adapter boundary;
- Strategy Profile versioning;
- append-only audit events;
- testing layers и CI;
- deployment assumptions и secrets handling;
- минимальный UI shell, если он необходим для foundation.

Объясни причины выбора. Сравни альтернативы только там, где это меняет стоимость/риск.

Особые ограничения:
- Не встраивай торговые правила в React.
- Не используй mock fallback при ошибке real provider.
- Не смешивай stock 4PS phase с market regime.
- Не добавляй брокерское исполнение.
- Не добавляй Short profile без отдельного ACCEPTED decision.
- Сохраняй воспроизводимость и Strategy Profile version в каждом расчёте.

Выдай implementation plan по Task ID из 05-IMPLEMENTATION-BACKLOG.md, список файлов, риски, команды проверки и acceptance criteria. Никаких изменений файлов до моего одобрения плана.
```

### Промпт 5 — реализация одной задачи backlog

```text
Реализуй только задачу [TASK-ID: например B1.1].

Источник требований:
- docs/spec/05-IMPLEMENTATION-BACKLOG.md — задача и acceptance criteria;
- соответствующие разделы docs/spec/00-MASTER-SPEC.md;
- docs/spec/02-ARCHITECTURE-AND-DATA.md;
- docs/spec/04-VALIDATION-AND-TESTING.md.

Перед изменениями:
1. Покажи точные acceptance criteria.
2. Изучи зависимые модули и текущее состояние Git.
3. Предложи минимальный план файловых изменений.
4. Перечисли риски и тесты.
5. Остановись и дождись моего подтверждения плана.

После подтверждения:
- реализуй только эту задачу;
- добавь/обнови тесты до или вместе с кодом;
- не меняй тесты так, чтобы просто скрыть дефект;
- не добавляй unrelated refactoring;
- не вводи неутверждённые торговые параметры;
- не создавай фиктивные данные, которые можно спутать с историческими рыночными данными;
- не делай commit и push без моего отдельного разрешения.

В конце выполни необходимые lint/typecheck/unit/integration tests. Сообщи точные команды и реальные результаты. Если какая-либо проверка не запускалась — явно напиши это.

Формат отчёта:
- Task ID;
- changed files;
- implementation summary;
- requirements traceability;
- tests run + results;
- known limitations;
- acceptance criteria: PASS/FAIL;
- рекомендуемый следующий Task ID.
```

### Промпт 6 — независимый Verifier

```text
Ты — независимый Senior Engineer / QA Verifier. Не являешься автором этой реализации.

Проверь задачу [TASK-ID]. Прочитай спецификацию и самостоятельно исследуй diff:
- docs/spec/05-IMPLEMENTATION-BACKLOG.md;
- относящиеся разделы Master / Architecture / Methodology / Testing;
- git diff и изменённые файлы;
- тесты и конфигурацию проекта.

Не редактируй файлы. Не полагайся на отчёт Implementer — проверь утверждения самостоятельно.

Проверь:
1. Каждое acceptance criterion задачи.
2. Нет ли неутверждённых предположений или выдуманных торговых правил.
3. Нет ли дублирования domain logic в UI.
4. Обработаны ли unknown / stale / missing / invalid data.
5. Есть ли boundary tests и негативные сценарии.
6. Не ломает ли изменение ранее принятые контракты и версии данных.
7. Действительно ли запущенные команды завершаются успешно.
8. Нет ли секретов, незащищённых endpoint, случайных файлов или опасных Git-операций.

Выдай один итоговый статус: PASS / PASS WITH NON-BLOCKING NOTES / FAIL.
Для каждого замечания укажи severity, file:line, почему это нарушение, шаг воспроизведения и требуемое исправление.
Не предлагай PASS, если хотя бы один обязательный acceptance criterion не выполнен или не проверен.
```

### Промпт 7 — EPIC review / release gate

```text
Проведи независимое итоговое ревью EPIC [EPIC-ID]. Код не меняй.

Сверь все задачи EPIC с backlog и спецификациями. Проверь:
- все task acceptance criteria;
- все verifier reports;
- результаты build, lint, typecheck, unit/integration/e2e;
- связанные golden fixtures;
- архитектурные и методологические decision records;
- миграции, обратную совместимость и audit trail;
- безопасность данных и поведение при сбое провайдера;
- отсутствие ложных Live сигналов и неявного mock fallback.

Сформируй:
1. EPIC traceability matrix.
2. Passed / failed / not tested.
3. Critical and major findings.
4. Риски для следующего EPIC.
5. Решение: ACCEPT / ACCEPT WITH NOTES / REJECT.
6. Точный список задач, необходимых для закрытия EPIC.

Не меняй статус задач и не создавай commit. Статус ACCEPT допустим только при выполнении всех обязательных release gates.
```

## 6. Рекомендуемый ритм одной задачи

Для каждой задачи повторяйте:

```text
/clear
Промпт 5 → согласование плана → реализация → отчёт

# Новая сессия или отдельный контекст verifier
/clear
Промпт 6 → PASS / FAIL

# Только после PASS
Просмотри git diff и git status. Подготовь commit message,
но не выполняй commit до моего разрешения.
```

Не очищайте сессию до получения отчёта по текущей задаче. В Git используйте короткие ветки по EPIC или feature, например `epic-b/foundation`, `epic-c/market-data`, и регулярно сохраняйте работающие состояния.

## 7. Рекомендуемый стартовый порядок Apex V2

1. A0.1 — Extract source rules.
2. A0.2 — Resolve Phase 1–4 criteria.
3. A0.3 — Resolve entry/Bull Flag rules.
4. A0.4 — Resolve risk and exit profiles.
5. A0.5 — Resolve long/short scope.
6. B1.1 — Create V2 workspace and CI.
7. B1.2 — Define domain package boundaries.
8. B1.3 — Define API schemas and error codes.
9. B1.4 — Add Strategy Profile registry/versioning.
10. B1.5 — Add append-only audit event model.
11. Затем EPIC C — Data Foundation.
12. Только после этого — индикаторы и автоматическая классификация 4PS.

Порядок может быть уточнён по зависимостям, но нельзя пропускать Methodology Freeze и Data Foundation ради раннего UI.

## 8. Что запрещено делать без отдельного решения

- Генерировать весь продукт одним запросом.
- Считать синтетические OHLCV реальной историей.
- Смешивать Mock / Research / Paper / Live data.
- Включать Short, leverage, options или broker execution по умолчанию.
- Выдумывать thresholds для Phase 1–4, Bull Flag, ATR и risk caps.
- Создавать entry intent на Phase 3 без подтверждённой Phase 4.
- Использовать незакрытые/будущие бары для исторического сигнала.
- Делать auto-fallback на mock при проблеме провайдера.
- Удалять историю решений, стопов и закрытых сделок.
- Обходить permissions или пушить напрямую в protected/main.

---

## 9. Официальные материалы Claude Code

Перед использованием проверьте актуальные инструкции Anthropic:

- Overview: https://code.claude.com/docs/en/overview
- Anthropic best practices: https://www.anthropic.com/research/claude-code-best-practices
- First day in Claude Code: https://support.claude.com/en/articles/14552382-your-first-day-in-claude-code
- Power user tips: https://support.claude.com/en/articles/14554000-claude-code-power-user-tips

Интерфейс и набор команд Claude Code обновляются; при расхождении следуйте актуальной документации.
