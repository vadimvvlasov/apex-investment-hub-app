# Apex V2 Specification Pack

Этот пакет — стартовая документация для новой версии Apex Investment Decision System.

## Состав

- `00-MASTER-SPEC.md` — основной PRD + functional/non-functional + architecture/product requirements + release criteria.
- `01-METHODOLOGY-RULEBOOK.md` — формализованная модель 4PS и registry правил.
- `02-ARCHITECTURE-AND-DATA.md` — bounded contexts, persistence, provider contracts, data correctness.
- `03-UX-UI-SPEC.md` — навигация, экраны и UX states.
- `04-VALIDATION-AND-TESTING.md` — тестовая стратегия, golden fixtures и release gates.
- `05-IMPLEMENTATION-BACKLOG.md` — EPICs, tasks и verifier checklist.
- `06-DECISIONS-TEMPLATE.md` — журнал открытых решений для владельца продукта.

## Процесс разработки

- `process.md` — Graph Engineering: роли, граф, гейты, labels, одна задача = одна чистая сессия.
- `team/` — инструкции ролей: `pm.md`, `software-engineer.md`, `qa-engineer.md`, `product-owner.md`.
- `task-template.md` — шаблон groomed issue.
- `07-CLAUDE-CODE-PLAYBOOK.md` — установка, порядок EPIC, запреты.

## Как использовать

1. Начать с `06-DECISIONS-TEMPLATE.md` и закрыть D-001–D-016, сверив предоставленные видео и Stock Market Blueprint.
2. Зафиксировать утверждённую версию правил в `01-METHODOLOGY-RULEBOOK.md`.
3. Принять архитектурные решения по data provider, backend и deployment.
4. Реализовывать backlog строго по EPIC и dependency order.
5. Не начинать торговые сигналы Live/Paper до прохождения methodology/data/risk gates.

**Текущий статус пакета: Draft 0.1.0.** Он пригоден для проектирования и оценки задач, но не является готовым к Live trading правилом до закрытия открытых решений.
