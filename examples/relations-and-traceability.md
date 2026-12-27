# Словарь отношений и пример трассируемости

```text
Goal —decomposesTo→ Direction —realizedBy→ Programme —delivers→ System
Programme —consumes→ BudgetEnvelope —scheduledBy→ Milestone —governedBy→ Organisation
System —satisfies→ Requirement —comprises→ Asset —interfacesWith→ System —occupies→ SpatialObject
Asset —representedBy→ IFC / STEP / AAS / GIS resource —classifiedAs→ ClassificationCode —maintainedBy→ Organisation
Requirement —verifiedBy→ VerificationEvidence —locatedIn→ SpatialObject / LandParcel

# OKSM-EXEC: иерархия работ и управление исполнением
Portfolio —contains→ Programme —comprises→ Project —decomposesTo→ WorkPackage —decomposesTo→ Task
WorkPackage —delivers→ Deliverable —satisfies→ Requirement —verifiedBy→ VerificationEvidence
Project —affects→ System / Asset —fundedBy→ BudgetLine —governedBy→ StageGate
Task / Milestone —dependsOn→ Task / Milestone  [тип FS/SS/FF/SF + лаг]
RoleAssignment —assignedTo→ WorkPackage / Task / StageGate  [R/A/C/I, без ПДн]

# OKSM-BALANCE: экономика, ресурсы и плановые балансы
Programme / Project —consumes→ ResourceNode —constrainedBy→ BalanceSheet / Constraint
BalanceSheet —uses→ BalanceModel / NormativeCoeff / ScenarioSet —produces→ BalanceLine
ScenarioSet —parameterizes→ BalanceModel —feeds→ PlanTarget
BalanceLine —constrains→ Programme / Project / Asset —affects→ Decision
ResourceNode —classifiedBy→ ClassificationCode (ОКВЭД/ОКПД2/SKOS) —measuredIn→ Unit (QUDT/UCUM)
```

Пример сквозной цепочки объекта и работ:

| Уровень | Сущность | Canonical ID | Источник истины |
| --- | --- | --- | --- |
| L0 | Цель | `demo:goal:example` | ArchiMate/StrictDoc |
| L1 | Направление | `demo:direction:example` | ArchiMate/LinkML |
| L2 | Программа | `demo:programme:example` | SysML v2/LinkML |
| L3 | Система | `demo:system:example` | SysML v2 |
| L4 | Актив/здание | `demo:asset:example` | IFC/CDE |
| L5 | Компонент/материал | `demo:part:example` | STEP/LinkML |
| Проверка | Требование/испытание | `demo:requirement:example` | StrictDoc/VerificationEvidence |
| OKSM-EXEC | Пакет работ → результат → Gate | `demo:work_package:example` → `demo:deliverable:example` → `demo:stage_gate:example` | PMIS/Git-реестры (WBS, RAID, решения) |
| OKSM-BALANCE | Баланс → строка → норматив → сценарий | `demo:balance_sheet:example` → `demo:balance_line:example` → `demo:normative_coeff:example` → `demo:scenario_set:baseline` | Доменные балансовые модели/реестры нормативов |

Трассировка и матрица строятся запросом к графу/реестру по canonical_id; ссылки на BIM/ГИС/STEP-артефакты даются через манифесты/алиасы. WBS-элементы не копируют объектную иерархию: связь задаётся отношениями `delivers`, `affects`, `satisfies`, `verifiedBy`.
