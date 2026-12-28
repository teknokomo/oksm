---
name: oksm-governance-adr-cr
description: "Governance OKSM: ADR, Change Request, SemVer, обратная совместимость, CHANGELOG и human gates. Использовать при нормативных и breaking изменениях."
---

# Governance: ADR и Change Request (`oksm-governance-adr-cr`)

## Когда применять
- Нормативные изменения требований/схем/шаблонов/конформанса; breaking-изменения; изменения baseline/версии.
- Подготовка ADR, Change Request и записей `CHANGELOG.md`.

## Правила
1. Нормативное изменение → ADR в `decisions/` (контекст, решение, альтернативы, последствия/совместимость, проверки), запись в `CHANGELOG.md`, при необходимости обновление `VERSION`/SemVer.
2. Классификация совместимости: breaking (MAJOR), новая функциональность (MINOR), исправление/уточнение (PATCH); до релиза 0.1.0 изменения фиксируются в `[Unreleased]`, но совместимость оценивается.
3. **Human gates:** ИИ готовит черновик ADR/CR в статусе `proposed`; утверждение/принятие — только уполномоченная роль/человек. Автономное изменение baseline/status запрещено.
4. Изменения проходят impact analysis, L1-проверки и независимое ревью (L2/L3 по риску).
5. Публичные коммиты — на английском, короткие, в повелительном наклонении; без внутренних подробностей; push в GitHub только по явному разрешению.
6. Профили/реализации не копируют ядро и объявляют совместимый диапазон версий.

## Порядок работы
1. Заполнить `templates/agent/impact.yaml`, определить риск и затронутые C-требования.
2. Подготовить/обновить ADR по `templates/adr.md` и запись `CHANGELOG.md`.
3. Обновить версию/совместимость и миграционные заметки, если нужно.
4. Запустить `python3 scripts/agent-guards/verify.py`; приложить evidence в PR/задаче.
5. Для high/critical — получить одобрение человека до перевода статуса/baseline.

## Запрещено
- Менять нормативные требования «по ходу» без ADR/CHANGELOG.
- Агенту самому утверждать ADR, baseline, бюджет/план/норматив или юридически значимый документ.
- Force-push, обход hooks/CI, скрытие failing checks.

## Ссылки
- `templates/adr.md`, `templates/change-request.md`, `decisions/`, `CHANGELOG.md`, `docs/06-governance-and-ai.md`, `templates/agent/review.yaml`
