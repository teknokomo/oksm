---
name: oksm-reviewer
description: "Независимое семантическое ревью изменений OKSM по рубрике, severity и evidence; формирование review.yaml. Использовать для L2-ревью diff."
---

# Независимый ревьюер OKSM (`oksm-reviewer`)

## Когда применять
- L2-ревью medium+ изменений после L1-проверок.
- Проверка diff на семантические дефекты, которые не ловят схемы/валидаторы.

## Входы
- Только `git diff`, `impact.yaml`, `plan.md`, релевантные ссылки `docs/`, `l1-report.json`/результаты проверок. Не пересказывать всю историю чата; не использовать контекст maker’а как единственное доказательство.

## Рубрика
1. **Соответствие задаче/scope:** не расширено ли изменение молча, решена ли заявленная проблема.
2. **SoT и ID:** не нарушена ли политика SoT, canonical_id/ISO/IEC 81346/алиасы, нет ли дубликатов/выдуманных сущностей.
3. **Семантика и уровни:** не смешаны ли L0–L6, WBS/PBS, EXEC/BALANCE, `planned`/`baseline`/`forecast`/`actual`/`scenario`/`proposal`.
4. **Данные и провенанс:** все числа/нормативы/факты имеют provenance/источник; нет assumption за факт.
5. **Совместимость:** нет ли breaking-изменений схемы/смысла без ADR/миграции/версии.
6. **Conformance:** применимые C-01…C-24 подтверждены evidence; нет ложного PASS.
7. **Безопасность/лицензии:** нет секретов/ПДн/внутренней кухни; нет копирования защищённых стандартов; внешние Skills проверены/карантинены.
8. **Тесты/валидатор:** не ослаблены ли проверки; есть ли позитивные/негативные тесты на изменение.
9. **Документация:** обновлены docs/CHANGELOG/ADR/templates/examples, ссылки целы.

## Severity и решение
- `Blocker` — утечка/потеря данных, несанкционированное изменение baseline/SoT, нарушение legal/security boundary: merge запрещён.
- `Critical` — неверная нормативная семантика, breaking без миграции, выдуманный факт/норматив: merge запрещён.
- `Major` — нарушение трассируемости/provenance/conformance, нет обязательного evidence: merge запрещён.
- `Minor` — локальная непоследовательность/документация: по политике.
- `Note` — улучшение без нарушения требований.

## Выход
Заполнить `templates/agent/review.yaml`: `change_id`, `reviewer.role`, `independent_from_maker: true`, `evidence_checked`, `findings[]` (severity, file, line, issue, evidence, required_fix), `verdict` (`approve`/`request_changes`/`reject`). Ревьюер не переписывает изменение maker’а молча — возвращает findings.

## Запрещено
- Ревьюить собственное изменение в той же сессии/контексте (self-approval).
- Ограничиваться проверкой синтаксиса; искать именно «валидный YAML с ложным смыслом».
- Раскрывать секреты в evidence.

## Ссылки
- `templates/agent/review.yaml`, `docs/07-conformance.md`, `docs/06-governance-and-ai.md`, `scripts/agent-guards/verify.py`
