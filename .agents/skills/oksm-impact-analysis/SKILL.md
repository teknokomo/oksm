---
name: oksm-impact-analysis
description: "Анализ влияния изменения OKSM/OMSK-MEA: затронутые docs, LinkML, шаблоны, валидаторы, тесты, conformance и совместимость; шаблон impact.yaml. Использовать до внесения правок."
---

# Анализ влияния изменения (`oksm-impact-analysis`)

## Когда применять
- Перед любым изменением нормативного документа, LinkML-схемы, шаблона, валидатора, conformance или состава сущностей.
- При получении CR/задачи, где неочевидны затронутые артефакты и риск.

## Входы
- Формулировка задачи/CR, текущий `git status`/`git diff`, релевантные `docs/`, `schemas/linkml/oksm_core.yaml`, `templates/`, `validators/validate.py`, `tests/`, `decisions/`.

## Порядок работы
1. Классифицировать изменение: docs-only, schema/contract, template, validator/tests, profile/implementation, research-only.
2. Найти затронутые сущности: разделы `docs/00–12`, классы/слоты/перечисления LinkML, шаблоны, примеры, требования conformance `C-01…C-24`, ADR.
3. Проверить обратную совместимость: меняется ли смысл существующих полей/классов/ID/статусов; нужна ли миграция или повышение версии по SemVer.
4. Определить обязательные обновления по цепочке:
   `docs → LinkML → производные JSON Schema/SHACL/JSON-LD → templates → validators → tests → examples → CHANGELOG/ADR`.
5. Оценить риск:
   - `low` — опечатки/уточнения без семантики;
   - `medium` — новые шаблоны/уточнения правил без breaking;
   - `high` — новые нормативные классы/правила, conformance, SoT/ID-политика;
   - `critical` — baseline, бюджеты/планы/нормативы, breaking-совместимость, юридически значимые документы, безопасность/ПДн, критические модели.
6. Заполнить `templates/agent/impact.yaml` (можно сохранить в рабочей ветке/артефакте задачи), зафиксировать `human_gates` и `unknowns`.
7. Для high/critical — остановиться до подтверждения плана человеком.

## Проверки
- Нет пропущенных артефактов из цепочки выше.
- Для каждого затронутого требования C-xx указано, как оно проверяется (validator/test/reviewer).
- Для неизвестных данных явно указаны `TBD`/`assumption`, а не догадки.

## Запрещено
- Начинать правки до анализа влияния на high/critical задачах.
- Считать «зелёный» `validate.py` доказательством отсутствия семантического влияния.

## Ссылки
- `templates/agent/impact.yaml`, `docs/07-conformance.md`, `docs/02-source-of-truth.md`, `docs/06-governance-and-ai.md`
