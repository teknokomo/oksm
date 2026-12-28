---
name: oksm-exec-delivery
description: "Контур OKSM-EXEC: портфель, программы, проекты, WBS (отдельно от L0–L6/PBS), Stage Gates, RACI/RAID, бюджеты и приёмка. Использовать для задач управления исполнением."
---

# Управление исполнением OKSM-EXEC (`oksm-exec-delivery`)

## Когда применять
- Изменения `docs/11-portfolio-programme-project-management.md`, классов/шаблонов OKSM-EXEC, реестров портфеля/программ/проектов/WBS/рисков/приёмки.
- Проверка иерархии работ, Stage Gates, зависимостей и RACI/RAID.

## Правила и модель
1. Иерархия: портфель → программа → проект → подпроект/поток → пакет работ → задача/операция; у каждого элемента canonical ID, владелец, статус, родитель и связи.
2. **WBS ≠ PBS/SBS:** иерархия работ отделена от объектной иерархии L0–L6; связь через `delivers`, `affects`, `satisfies`, `verifiedBy`.
3. Типизированные зависимости (`FS`/`SS`/`FF`/`SF` + лаг), вехи и Stage Gates с критериями входа/выхода и решением (`pending`/`approved`/`rejected`/`conditional`).
4. RACI/RAM: роли/организации без ПДн; разделение спонсора/куратора, руководителя проекта, владельца пакета работ; функции PMO по масштабу.
5. RAID, бюджетные линии, результаты и свидетельства приёмки связаны с требованиями/артефактами; семантика `planned`/`baseline`/`forecast`/`actual`/`scenario`/`proposal` не смешивается.
6. Цикл управления: Plan → Authorize → Execute → Observe → Compare → Diagnose → Propose → Decide → Rebaseline; ИИ — только read/analyze/propose.

## Порядок работы
1. Проверить, что изменение относится к OKSM-EXEC, а не к объектной модели L0–L6.
2. Обновить `docs/11`, при необходимости `schemas/linkml/oksm_core.yaml`, шаблоны `portfolio-register.yaml`, `wbs-register.yaml`, `stage-gate-checklist.md`, `raci-matrix.yaml`, `risk-register.yaml`, `examples/management-and-balance-example.yaml`.
3. Проверить ацикличность WBS, наличие владельца/результата/критериев приёмки, связь с требованиями/балансами.
4. Обновить conformance C-13…C-16/C-21/C-24 и тесты/валидатор при новых обязательных правилах.

## Запрещено
- Копировать BIM/ГИС-дерево в WBS или WBS в PBS.
- Утверждать Stage Gate или baseline автоматически/агентом.
- Дублировать вручную задачи PMIS в графе как SoT; граф — проекция/ссылки.

## Ссылки
- `docs/11-portfolio-programme-project-management.md`, `docs/07-conformance.md`, `templates/wbs-register.yaml`, `templates/stage-gate-checklist.md`
