# 03. Идентификаторы, связи и provenance

## Трёхслойная идентификация

1. **Канонический ID (`canonical_id`)** — неизменяемый машинный ключ, например `mp:asset:01J...`; формат `namespace:kind:value` (ULID/UUIDv7 либо стабильный slug для реестровых записей). Служит первичным ключом в LinkML/реестрах и узлом графа. Выбор ULID или UUIDv7 — проектное решение профиля/реализации, фиксируется ADR.
2. **Инженерное обозначение ISO/IEC 81346** — функциональный (`=`), продуктовый (`-`), пространственный (`+`), типовой (`%`) аспекты; для оборудования/установок, энергетики, строительства, производственных систем (81346-10/12/14 — проверить редакции в профиле). Национальные классификаторы связываются с ISO/IEC 81346 детерминированной таблицей маппинга профиля.
3. **Нативные алиасы (foreign keys)** — `ifc_global_id` (идентификатор IFC-сущности, **не** глобальный ID проекта), кадастровый номер/LADM ID, AAS IRI, StrictDoc UID/ReqIF, SysML ID, STEP/QIF UUID, git-ref/бейзлайн. Официальные идентификаторы государственных систем сохраняются в юридически значимых документах.

Пример:

```yaml
canonical_id: mp:asset:01JXYZ0123456789ABCDEFGHJK
kind: PumpStation
name: Насосная станция НС-07
identifiers:
  - scheme: IEC81346
    value: "=W01.PS07"
  - scheme: IFC_GLOBALID
    value: "3hk..."
  - scheme: CADASTRE
    value: "..."
  - scheme: AAS
    value: "https://example.org/aas/ps07"
provenance:
  provenance_status: source
  provenance_source_ref: "registry:assets/ps07"
```

## Словарь отношений

Связи формируются из контролируемого словаря; свободный текст в связях запрещён. Базовый набор (расширяется profile-расширением):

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

Для зависимостей работ (`dependsOn`) дополнительно фиксируются `dependency_type` (FS/SS/FF/SF) и `lag`. Связи «работа → результат → требование → приёмка» обязательны для approved-элементов WBS. В названиях `kind` для управленческого контура рекомендуется использовать `portfolio`, `project`, `subproject`, `work_package`, `task`, `milestone`, `stage_gate`, `deliverable`, `risk`, `change_request`, `role_assignment`, `kpi`, `budget_line`, `verification_evidence`; для балансового — `balance_sheet`, `balance_line`, `resource_node`, `normative_coeff`, `scenario_set`, `plan_target`, `balance_model`, `constraint`, `price_index`, `resource_capacity`.

## Provenance

У каждого числового/фактического параметра фиксируется provenance:

| Значение | Смысл |
| --- | --- |
| `source` | Из внешнего источника/документа (указать source_ref) |
| `standard_ref` | Из стандарта/норматива |
| `catalog_ref` | Из справочника/каталога |
| `assumption` | Явное допущение (указать обоснование/владельца) |
| `calculation` | Результат расчёта (ссылка на артефакт/скрипт) |
| `simulation` | Результат симуляции (ссылка на модель/прогон) |
| `test` | Результат испытания/измерения |
| `estimate_tbd` | Оценка/гипотеза, требует уточнения |

Правило: `TBD`/`estimate_tbd` не превращается в подтверждённое число без артефакта; ИИ-агент и человек указывают provenance при каждом изменении. Сгенерированный агентом текст имеет статус `proposed` до человеческого ревью.

## Жизненный цикл сущностей

`draft` → `proposed` → `approved` → `baseline` → `obsolete` (для данных/артефактов); для требований/решений дополнительно change request/ADR. Утверждённые базовые линии неизменяемы; изменение — новой ревизией.
