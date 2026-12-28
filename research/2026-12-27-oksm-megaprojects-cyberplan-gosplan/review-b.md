# OKSM как стандарт метапроектов, управления проектами и плановых балансов: архитектура OKSM v0.2 для Киберплана

## Резюме исследования и фактическое состояние OKSM

**Главный вывод:** в проверенной на 27 декабря 2026 года версии OKSM уже есть сильное ядро **стандарта описания, системной инженерии и цифровой нити метапроекта**, однако он **ещё не является полноценным стандартом управления портфелями, программами, проектами, работами и плановыми балансами**. Это видно не только из отсутствующих деталей, но и из собственной формулировки OKSM: ядро определяет уровни L0–L6, федерацию источников истины, ID, требования, модели, governance и conformance, а календарный факт проектов отнесён к отдельной programme/project system.

Проверены публичные репозитории:

- `https://github.com/teknokomo/oksm`
- `https://github.com/teknokomo/oksm-omsk`

На момент проверки GitHub показывает для обоих репозиториев ветку `main` и по **4 коммита**; README ядра и профиля указывают статус **0.1.0 draft**, а CHANGELOG датирует релизную базу `0.1.0` **27.12.2026**. В `oksm` действительно присутствуют `docs/`, LinkML-схема, шаблоны, валидатор, тесты, ADR и experimental; в `oksm-omsk` — OMSK-MEA profile и `omsk-meta-core`.

**Ограничение проверки:** интерфейс GitHub, доступный исследованию, не отдал SHA HEAD, а REST/API и страницы истории коммитов через используемый веб-доступ не открылись. Поэтому я могу зафиксировать подтверждённые `main`, число коммитов, дату содержимого и версию `0.1.0`, но **не буду выдумывать SHA**. Для воспроизводимой публикации отчёта в самом OKSM следует добавить автоматически генерируемый `RESEARCH_BASELINE.yaml` с `repository`, `branch`, `commit_sha`, `standard_version`, `profile_version`, `retrieved_at`. GitHub сам рассматривает SHA как уникальный идентификатор конкретного состояния и рекомендует commit-specific archive для воспроизводимых снимков.

Фактическая схема `oksm_core.yaml` пока довольно тонкая. В ней определены `Goal`, `RenovationDirection`, `Programme`, `Requirement`, `System`, `Asset`, `Organisation`, `Role`, `Decision`, `Provenance`, `Identifier`; у `Programme` есть лишь `directions`, `milestones`, `budget_ref`. Отдельных классов `Project`, `WorkPackage`, `Task`, `Schedule`, `Dependency`, `Resource`, `Risk`, `Cost`, `Gate`, `Deliverable`, `Acceptance`, `KPI`, `Scenario`, `BalanceModel` нет.

При этом архитектурная основа удачна: стандарт прямо отделяет доменные SoT от генерируемого графа, запрещает превращать граф в вторичный источник истины, отделяет тяжёлые BIM/GIS/CAD-данные и ПДн и требует provenance, immutable baseline и human review для ИИ.

В OMSK-MEA это пока действительно **скелет**, а не функционирующая система проектного управления. `programmes.yaml` прямо говорит, что владельцы, сроки и бюджеты — `TBD`, а в `directions.yaml` владельцы и KPI также черновые.

Отсюда предлагается следующая формула:

> **OKSM — это федеративный стандарт инженерии и управления метапроектами: он связывает замысел, стратегию, территорию, портфели и программы, системы, активы, работы, эксплуатацию, ресурсы, показатели и доказательства в одну прослеживаемую цифровую нить, не подменяя специализированные инженерные, управленческие и юридические стандарты.**

Ключевое дополнение для v0.2 — перестать считать L0–L6 одновременно иерархией объекта и иерархией работы. В системной инженерии жизненный цикл системы и управление проектом являются связанными, но не тождественными предметами; ISO/IEC/IEEE 15288 описывает процессы жизненного цикла систем, а ISO 21500/21502/21503/21504 отдельно — контекст, проекты, программы и портфели.

**Рекомендация:** зафиксировать в OKSM четыре ортогональные структуры:

| Ось | Что описывает | Пример |
|---|---|---|
| **L-axis** | структура мира / System Breakdown Structure | L0 миссия → L3 энергосистема → L4 подстанция → L5 трансформатор |
| **W-axis** | структура работ / Work Breakdown Structure | portfolio → programme → project → work package → task → operation |
| **T-axis** | время и исполнение | phase → milestone → gate → activity → event |
| **E-axis** | экономика и ресурсы | demand → supply → resource allocation → balance → cost → funding |

Такой подход снимает одну из главных потенциальных ошибок OKSM: **подпроект или задача не должны автоматически становиться L3/L4 только потому, что они мельче проекта**. L3 — это уровень описываемой системы; `WorkPackage` — элемент WBS и может создавать объект L3, L4 или вообще только документ.

## OKSM как стандарт глобальных метапроектов и мастер-планов

### Презентационная рамка

OKSM можно позиционировать не как ещё одну методику мастер-плана, а как **«операционную систему долгосрочного преобразования сложной территории или системы»**.

Обычный мастер-план отвечает прежде всего на вопрос **«что и где должно измениться»**. OKSM должен дополнительно отвечать:

**зачем → какой результат → какая система → какое требование → какой проект → какая работа → какие ресурсы → кто отвечает → какая версия решения → чем доказано выполнение → что происходит в эксплуатации.**

Это соответствует мировой практике интеграции пространственного планирования с инфраструктурой и реализацией: UN-Habitat подчёркивает не только продукт планирования, но также процессы принятия решений и реализацию; сингапурский URA использует долгосрочное планирование горизонтом 50+ лет и периодические пересмотры.

Сильная сторона OKSM здесь — **федерация**, а не попытка создать универсальную мегамодель. CityGML предназначен для семантического представления и обмена городскими 3D-моделями, IFC — для информационных моделей сооружений и инфраструктуры, SysML v2 — для структуры, поведения, требований и верификации систем, ISO 19650 — для управления информацией об активах. Ни один из этих стандартов сам по себе не является моделью всей экономики, портфеля проектов и городской политики.

Именно поэтому исходная идея OKSM «федерация, а не монолит» инженерно обоснована.

### Куда помещаются традиционные документы

**Рекомендованное соответствие:**

| Традиционная сущность | OKSM | Основной SoT |
|---|---|---|
| Миссия, концепция развития | L0 | strategy repository + requirements |
| Стратегия социально-экономического развития | L0–L1 | юридически утверждённый документ + структурированная strategy model |
| Мастер-план | L0–L3 | strategy/GIS/portfolio federation |
| Генеральный план | L1–L3 | официальная ГИС/ИСОГД/юридически значимый документ |
| Схема территориального планирования | L1–L3 | официальный территориальный GIS/registry |
| Программа реновации | L1–L2 + W-axis | programme register/PMIS |
| Государственная/отраслевая программа | L1–L2 + W-axis | официальный реестр программы |
| Инвестиционный проект | W-axis + L2–L4 | PMIS + finance + engineering SoT |
| ТЭО/business case | Project/Programme evidence | document/requirements repository |
| ППТ | L3–L4 | юридически значимый документ + GIS |
| BIM-модель | L4–L5 | CDE/IFC |
| GIS/CityGML | L2–L4 | PostGIS/GIS |
| Реестр объектов | L3–L5 | asset registry / authoritative registry |
| Эксплуатационные процессы | L6 + T-axis | EAM/ERP/MES/BPM system |

Российские обязательные документы нельзя подменять объектами OKSM. Федеральный закон №172-ФЗ определяет собственную систему документов стратегического планирования, а Градостроительный кодекс устанавливает юридический статус документов территориального планирования, генплана и ППТ. В частности, территориальное планирование должно учитывать документы стратегического планирования, госпрограммы, инвестиционные программы и ФГИС ТП, а ППТ имеет установленный законом состав.

Следовательно, **OKSM должен быть интеграционным и трассировочным слоем над обязательными процедурами, но никогда не объявлять собственный YAML юридической заменой утверждённого генплана, ППТ, экспертизы или государственного реестра**.

Это стоит закрепить нормативным правилом:

`LegalArtifact —authoritativelyRepresents→ RegulatoryDecision`

а не наоборот.

### Чем OKSM потенциально лучше отдельного мастер-плана

У отдельного мастер-плана может быть прекрасная пространственная концепция, но обычно он не является одновременно архитектурой SoS, системой требований, WBS, конфигурационной базой, портфелем инвестиционных проектов и эксплуатационным цифровым потоком.

OKSM добавляет:

- прослеживаемость цели до требований, проектов и объектов;
- явные интерфейсы между транспортом, энергией, землёй, строительством и промышленностью;
- provenance и baseline;
- управление изменениями;
- повторное использование классификаторов и типовых решений;
- машинно-читаемую семантику;
- возможность impact analysis;
- безопасный слой ИИ поверх авторитетных данных.

SysML v2 специально усиливает консистентность и трассировку требований, структуры, поведения, анализа и verification; ISO 19650 охватывает управление информацией на протяжении жизненного цикла актива; NIST подчёркивает, что без общих моделей и интерфейсов цифровые двойники становятся фрагментированными и дорогими в интеграции.

Но преимущество существует только при **use-case-driven** реализации. Сам OKSM уже корректно перечисляет риски «модель всего сразу», «единая мегабаза» и «ложный цифровой двойник».

Поэтому OKSM не должен обещать «цифровой двойник всего Омска». Корректная формулировка — **набор совместимых цифровых моделей и двойников, связанных цифровой нитью и конкретными use cases**.

## Управление проектами и Киберплан: gap-анализ и целевая методология

Фактический OKSM v0.1.0 уже содержит портфель программ, владельцев, milestones и ссылку на бюджет, а нормативные conformance-требования требуют реестр направлений/программ, требования, ADR, baseline и provenance.

Но этого недостаточно для PMIS/Киберплана.

### Gap-анализ

| Область | v0.1.0 | Оценка |
|---|---|---|
| Portfolio / Direction | есть | **сильная база** |
| Programme | есть | **частично** |
| Project/Subproject | отдельного типа нет | **gap** |
| WBS | нет формальной модели | **критический gap** |
| Work Package / Task | нет | **критический gap** |
| Dependency | только отдельные доменные связи | **gap** |
| RACI/RAM | есть Role/Owner, полноценной RAM нет | **gap** |
| Schedule | milestones как строки | **критический gap** |
| Stage/Gate | упомянут как подход, сущности нет | **gap** |
| Resource capacity | нет | **критический gap** |
| Cost/budget baseline | только `budget_ref` | **критический gap** |
| Risk register | нет класса | **gap** |
| Procurement | нет | **gap** |
| Quality | нет модели | **gap** |
| Configuration | ADR/baseline уже сильны | **частично** |
| Requirements | есть | **сильная база** |
| Verification | `verified_by` есть | **частично** |
| Acceptance | нет формальной сущности | **gap** |
| KPI | строковый список | **недостаточно** |
| PMO/governance | частично | **gap** |
| AI agent governance | есть базовые guardrails | **хорошая база** |
| Actual progress / earned value | нет | **gap** |

PMI определяет WBS как структуру полного объёма работ и основу для расписания, бюджета, рисков и performance tracking. ISO 21502 применим к predictive, iterative, adaptive и hybrid delivery, поэтому не требуется выбирать между «ГОСТовым waterfall» и agile в самом ядре.

ISO 21503 и 21504 отдельно охватывают programme и portfolio management, ISO 21505 — governance, включая sponsor, steering committee и PMO.

**Поэтому для OKSM v0.2 правильнее принять ISO 21500-family как терминологическую рамку управления, а не изобретать собственную теорию PM.**

PMBOK 8 также ориентирован на value delivery, governance, scope, schedule, finance, stakeholders, resources, risk и расширяет охват AI, PMO и procurement.

PRINCE2 7 полезен как референс для ролей, непрерывных management practices и последовательности процессов; Stage-Gate — для investment/technical decision gates.

SAFe и LeSS **не следует помещать в нормативное ядро**: это варианты организации продуктовой разработки. Например, LeSS сознательно строится вокруг одного Product Backlog, одного Product Owner и нескольких команд, что применимо далеко не ко всем инфраструктурным метапроектам.

CMMI лучше использовать для оценки зрелости организационных процессов, IPMA ICB4 — для компетентностных профилей людей, а не как объектную модель Киберплана.

### Что должно войти в ядро OKSM

**Нормативно в core:**

`Portfolio`, `Programme`, `Project`, `WorkPackage`, `Task`, `Activity`, `Milestone`, `Gate`, `Deliverable`, `Dependency`, `ResourceDemand`, `ResourceAssignment`, `ScheduleBaseline`, `CostBaseline`, `Risk`, `Issue`, `Decision`, `ChangeRequest`, `AcceptanceCriterion`, `VerificationEvidence`, `Metric`, `Target`, `ActualObservation`, `RoleAssignment`.

Также обязательны отношения:

`decomposesTo`, `containsWork`, `precedes`, `dependsOn`, `blocks`, `delivers`, `realizes`, `satisfies`, `verifiedBy`, `acceptedBy`, `assignedTo`, `accountableTo`, `consumesResource`, `fundedBy`, `procures`, `affectedByRisk`, `measuredBy`, `contributesToTarget`.

**В профиль:** российские процедуры госпрограмм, закупок, бюджетной классификации, экспертизы, градостроительного законодательства, ОКПД2/ОКВЭД и региональных документов.

**В реализацию:** Jira/GitLab/ERPNext/Primavera/OpenProject/Universo и любые конкретные workflow.

Таким образом Киберплан перестаёт быть базой данных и становится **оркестратором цифровой нити**:

`L0 Goal → L1 Target → L2 Programme → Project → WBS → Deliverable → System/Asset → Requirement → Verification → Operational Event → KPI Actual`.

### Контур управления

Рекомендованный главный цикл Киберплана:

**Plan → Authorize → Execute → Observe → Compare → Diagnose → Propose → Decide → Rebaseline.**

ИИ допускается на стадиях Observe/Compare/Diagnose/Propose, но изменение approved/baseline должно оставаться решением полномочного человека или органа. Это продолжает уже существующее правило OKSM C-12 о запрете автономного изменения baseline ИИ-агентом.

Нужно также различить:

- **planned** — утверждённое намерение;
- **forecast** — текущая оценка будущего;
- **actual** — наблюдаемый факт;
- **scenario** — условная модель;
- **proposal** — предложение;
- **baseline** — зафиксированная конфигурация.

Это особенно важно для борьбы с ложной точностью.

## Плановые балансы, Госплан и современная вычислительная экономика

### Что из исторического опыта действительно полезно

Материальные балансы были важным инструментом советского планирования: они сопоставляли наличие и использование конкретных продуктов и ресурсов. Академическая литература по советской системе прямо описывает material balance как центральный операционный механизм административного распределения.

OGAS В. М. Глушкова был проектом общегосударственной автоматизированной системы сбора и обработки информации для учёта, планирования и управления; архивные материалы проекта перечисляют модели прогнозирования, планирования и оперативного управления.

Project Cybersyn в Чили действительно представлял собой раннюю сеть оперативной передачи производственных данных и кибернетического управления национализированным сектором, но существовал в очень специфическом политическом и технологическом контексте и не является доказательством возможности полностью автоматического управления всей экономикой.

Инженерно полезны от этих исторических систем не политические выводы, а пять идей:

**балансовые ограничения; быстрые обратные связи; иерархическое агрегирование; exception management; связь стратегического плана с операционными фактами.**

Недопустимый вывод: «достаточно собрать все данные и оптимизатор автоматически вычислит правильную экономику».

### Что используется сегодня

Input-output анализ не является историческим артефактом. Росстат публикует базовые таблицы «затраты–выпуск»; на странице национальных счетов доступны, в частности, базовые таблицы за 2021 год, а в 2026 году проводится федеральное обследование затрат для подготовки очередных таблиц. Росстат прямо указывает их применение для анализа межотраслевых связей, структурных изменений, расчётов и прогнозов.

OECD поддерживает национальные IOT и межстрановые ICIO, отображающие производство, потребление, инвестиции и международную торговлю; версия ICIO 2026 охватывает 80 экономик плюс rest-of-world и 50 отраслей, причём последние годы частично основаны на projected tables.

Eurostat/JRC FIGARO связывает национальные счета, торговлю и занятость и строит межстрановые supply-use/input-output таблицы; EXIOBASE добавляет экологические расширения, а Eora — environmental/social satellite accounts.

UN Statistics Division рассматривает supply-use и input-output tables как часть системы национальных счетов и описывает их как согласованный способ связать supply, intermediate use, final consumption, capital formation и exports.

CGE-модели сегодня применяются, например, Всемирным банком для контрфактического анализа политики и сценариев. System Dynamics применяется к социально-экономическим, экологическим, управленческим и городским системам.

Следовательно, **Киберплану не нужна «одна экономическая модель»**. Ему нужна федерация моделей.

### Рекомендуемый Economic & Balances Continuum

Не вводить `L1.5`.

Это смешало бы структуру объекта с типом анализа и нарушило бы главный архитектурный принцип OKSM.

Вместо этого ввести **третий сквозной контур**:

**Economy / Resources / Balances / Scenarios — ERBS.**

Тогда:

- L0 задаёт ограничения и policy objectives;
- L1 — KPI, resource envelopes, macro targets;
- L2 — programme demand и инвестиционные envelopes;
- L3–L5 — физические потребности, мощности, BOM/BOP, ресурсы;
- L6 — actual production, consumption, workforce, energy, logistics;
- ERBS агрегирует и балансирует данные через все уровни.

Предлагаемая типология:

| Модель | Что авторитетно | Что вычисляется |
|---|---|---|
| Input-output | официальная IOT/SUT + классификаторы | Leontief coefficients, multipliers, scenario impacts |
| Материальный баланс | запасы, мощности, обязательства | surplus/deficit |
| Энергобаланс | generation/consumption/meter facts | forecast deficit, dispatch scenarios |
| Labour balance | штат/компетенции/демография | demand-gap scenarios |
| Investment balance | approved budgets/funding | financing gap |
| Transport balance | network/capacity/OD facts | flows, bottlenecks |
| Land balance | cadastral/GIS facts | allocation scenarios |
| Natural-resource balance | inventories/limits | depletion/constraint scenarios |
| Financial model | accounting/treasury SoT | NPV, cash-flow scenario |
| CGE/SD/optimization | модель + calibrated inputs | scenario read-model |

Очень важное правило:

**`ModelResult` никогда не является автоматически `PlanCommitment`.**

Оптимизатор может сказать «вариант X минимизирует стоимость при ограничениях Y»; решение о принятии X — отдельный `Decision`.

## Формальная модель OKSM v0.2, conformance и guardrails

### Предлагаемое LinkML-расширение

Сделать не один гигантский `oksm_core.yaml`, а модули:

```text
schemas/linkml/
  oksm_core.yaml
  oksm_work.yaml
  oksm_governance.yaml
  oksm_measurement.yaml
  oksm_economy.yaml
  oksm_evidence.yaml
```

`oksm_core` должен остаться минимальным.

Пример рекомендуемой модели:

```yaml
classes:
  WorkItem:
    is_a: Entity
    abstract: true
    slots:
      - parent_work
      - produces
      - planned_start
      - planned_finish
      - actual_start
      - actual_finish
      - responsible_roles

  Project:
    is_a: WorkItem
    slots:
      - programme
      - business_case_ref
      - schedule_baseline
      - cost_baseline

  WorkPackage:
    is_a: WorkItem

  Task:
    is_a: WorkItem

  Dependency:
    slots:
      - predecessor
      - successor
      - dependency_type
      - lag

  Gate:
    is_a: Entity
    slots:
      - gate_type
      - entry_criteria
      - exit_criteria
      - decision_ref

  Metric:
    is_a: Entity
    slots:
      - quantity_kind
      - unit
      - aggregation_method

  Observation:
    is_a: Entity
    slots:
      - metric
      - subject
      - observed_value
      - observed_at

  Scenario:
    is_a: Entity
    slots:
      - assumptions
      - model_refs
      - baseline_scenario

  Balance:
    is_a: Entity
    slots:
      - balance_type
      - period
      - geography
      - commodity
      - unit
      - supply
      - use
      - residual
      - scenario
```

Для физических величин нельзя использовать неструктурированные строки. Нужны `QuantityKind`, `Unit`, `Currency`, `PriceBasis`, `Period`, `SpatialScope`, `ClassificationCode`.

Для input-output нужны как минимум:

`EconomicActivity`, `Product`, `InstitutionalSector`, `Region`, `Flow`, `SupplyUseTable`, `InputOutputTable`, `TechnicalCoefficientMatrix`, `FinalDemand`, `ValueAdded`, `SatelliteAccount`.

Для натуральных балансов:

`Commodity`, `Stock`, `Capacity`, `Production`, `Import`, `Export`, `IntermediateUse`, `FinalUse`, `Loss`, `Reserve`.

Универсальное балансное ограничение:

\[
OpeningStock + Production + Imports + OtherSupply =
IntermediateUse + FinalUse + Exports + Losses + ClosingStock
\]

в соответствующей единице измерения.

Результат проверки должен сохранять `residual`, а не принудительно «сходить в ноль»: ненулевой остаток может быть диагностически важен.

### Source of Truth

Рекомендуется разделить четыре слоя:

**Authoritative Facts:** утверждённые бюджеты, кадастр, contracts, actual metering, официальная статистика.

**Authoritative Models:** утверждённая модель расчёта/версия коэффициентов.

**Derived Results:** forecast, optimization, Leontief multipliers, simulation outputs.

**Decision Records:** решения, которые превращают выбранные derived results в плановые ограничения.

Такое разделение совместимо с нынешней моделью OKSM, где граф — read-model и provenance различает source, calculation, simulation, assumption и test.

### Проверяемый conformance v0.2

Нынешние C-01…C-12 уже являются хорошей основой: single SoT, canonical ID, requirements traceability, provenance, immutable baseline, CI, privacy и AI review.

Предлагается добавить:

**C-13 Work/Object separation:** каждый `WorkItem` отделён от deliverable/system/asset.

**C-14 WBS completeness:** каждый approved Project имеет ровно один root WBS и нециклическую декомпозицию.

**C-15 Schedule integrity:** зависимости образуют валидный граф; milestones/gates имеют критерии.

**C-16 Responsibility:** каждый approved WorkPackage имеет accountable role.

**C-17 Financial traceability:** approved project имеет funding/cost baseline либо явный `not_applicable`.

**C-18 Risk:** каждый L2 Project проходит risk review.

**C-19 Acceptance:** каждый deliverable имеет acceptance criteria.

**C-20 Measurement:** каждый KPI имеет единицу, метод измерения, период и SoT.

**C-21 Scenario separation:** scenario/forecast/actual/target невозможно спутать типами.

**C-22 Balance reproducibility:** каждый баланс воспроизводится из versioned inputs + model version.

**C-23 Model decision separation:** simulation/optimization result не меняет plan baseline без Decision.

**C-24 Legal non-substitution:** профиль явно маппит OKSM artifacts на юридически обязательные документы и никогда не декларирует несуществующую юридическую эквивалентность.

### Приёмка пилота

Пилот считается успешным не по красивому 3D-визуализатору, а если:

| Проверка | Минимальный критерий |
|---|---|
| Strategy trace | ≥95% pilot targets связаны с programme/project |
| WBS | 100% pilot projects имеют WBS |
| Ownership | 100% approved WP имеют accountable role |
| Requirements | ≥95% approved requirements имеют owner и provenance |
| Interfaces | ≥90% critical interfaces формализованы |
| Schedule | 100% approved gates имеют entry/exit criteria |
| Economics | минимум один воспроизводимый физический баланс |
| Finance | project cost ↔ funding trace для пилота |
| Evidence | acceptance evidence для каждого завершённого deliverable |
| Reproducibility | rebuild graph/read-model from zero |
| AI | 0 autonomous baseline modifications |
| Legal | экспертно проверен mapping обязательных документов |

Часть критериев продолжает уже установленные OKSM thresholds ≥95% требований, ≥90% interfaces, 100% воспроизводимых отчётов и restore-from-zero.

### Guardrails для плановой системы

Исторический урок централизованного планирования — не в том, что балансы бесполезны, а в том, что качество оптимизации ограничено качеством информации, агрегированием, задержками и институциональными стимулами. Именно поэтому современные OECD/Eurostat IO-наборы явно различают наблюдаемые, гармонизированные и projected данные.

Для OKSM нужны обязательные guardrails:

1. любое число имеет provenance;
2. forecast не masquerades as actual;
3. диапазоны предпочтительнее ложной точности;
4. каждое оптимизационное решение публикует assumptions и constraints;
5. альтернативные сценарии сохраняются;
6. критические модели проходят независимую верификацию;
7. ИИ не является субъектом утверждения;
8. ПДн остаются вне открытого графа;
9. доступ к чувствительным экономическим данным — RBAC/ABAC;
10. политически или коммерчески значимые изменения оставляют audit trail;
11. модель не должна скрывать нормативные или политические решения под видом «математической необходимости».

ISO 31000 требует интегрировать риск в governance, planning и decision-making; ISO 10007 задаёт дисциплину configuration management; ISO 55001 связывает performance, risk и expenditure активов. Эти стандарты логично использовать в профильных контурах OKSM, не копируя их полностью.

## План OKSM v0.2 и дорожная карта Киберплана

### Архитектура документов

Для ядра предлагается добавить:

```text
docs/
  10-work-management.md
  11-portfolio-programme-project.md
  12-wbs-and-deliverables.md
  13-schedule-gates-and-dependencies.md
  14-resources-costs-procurement.md
  15-risk-quality-configuration.md
  16-measurement-kpi-and-observations.md
  17-economic-balances-and-scenarios.md
  18-plan-execute-monitor-adjust.md
  19-legal-and-regulatory-mapping.md
  20-conformance-v0.2.md
```

Новые шаблоны:

`project-charter.yaml`, `wbs.yaml`, `schedule.yaml`, `raci.yaml`, `risk-register.yaml`, `decision-gate.yaml`, `resource-demand.yaml`, `cost-baseline.yaml`, `metric.yaml`, `scenario.yaml`, `balance.yaml`, `model-manifest.yaml`, `acceptance.yaml`.

Новые реестры профиля/реализации:

`projects`, `work_packages`, `resources`, `skills`, `risks`, `procurement_packages`, `funding_sources`, `metrics`, `scenarios`, `economic_activities`, `commodities`, `balance_models`, `model_runs`.

### Разделение ядро / профиль / реализация

**OKSM Core:** семантика, relations, lifecycle, WBS rules, scenario semantics, provenance, generic balance abstraction, conformance.

**OMSK-MEA:** российские классификаторы, региональная экономическая статистика, правовой mapping, конкретные KPI Омска, модели балансов Омской области, перечень программ.

**Kiberplan/Universo implementation:** UI, graph DB, workflows, agents, event bus, PMIS adapters, optimization engines, dashboards.

Это сохраняет нынешнее правильное правило OKSM: территориальная специфика не попадает в универсальное ядро.

### Дорожная карта

| Период | Результат |
|---|---|
| **0–3 месяца** | ADR «Object vs Work structure»; W-axis; Project/WP/Task/Gate/Dependency/RACI; revised LinkML; validator rules C-13…C-19; один end-to-end pilot |
| **3–6 месяцев** | resource/cost/risk/procurement/measurement schemas; actual-vs-plan loop; PMIS adapter; OMSK legal mapping; первый material/energy balance |
| **6–12 месяцев** | `oksm_economy`; IO/SUT adapter для Росстата; scenario/model registry; optimization interface; independent model validation; graph impact analysis |
| **после 12 месяцев** | несколько отраслевых балансов; portfolio optimization experiments; territorial digital twin slices; maturity/conformance certification approach |

Первый пилот стоит построить не на «всём Омске», а на уже заявленном срезе:

**L0 цель → L1 энергетика/территория → L2 «Омское море» → Project → WBS → L3 гидросистема → L4 насосная/шлюз → L5 оборудование → L6 operational measurements + energy/material balance.**

Второй пилот:

**энергетика ↔ ЖКХ ↔ транспорт** — именно здесь хорошо проверяются междисциплинарные interfaces и resource balances.

Третий:

**портфель → проект → закупка → актив → acceptance**, чтобы проверить, способен ли Киберплан управлять реальным исполнением, а не только моделями.

Современные примеры Сингапура и Китая показывают полезность связи долгосрочного стратегического планирования с пространственными и отраслевыми планами, однако это не означает, что их политико-институциональные модели должны переноситься в OKSM. NDRC прямо описывает задачу координации национальных, специальных, региональных и пространственных планов; сингапурский URA связывает долгосрочное землепользование и инфраструктурные потребности. Полезен **принцип согласования иерархий планов**, а не копирование государственного устройства.

Итоговая архитектурная формула для OKSM v0.2 поэтому должна быть такой:

**OKSM = System Model + Work Model + Governance Model + Economic/Resource Model + Evidence Model + Digital Thread.**

Не:

**OKSM = огромная единая база Омска.**

И не:

**OKSM = универсальный алгоритм Госплана.**

На 27 декабря 2026 года фактически реализованный OKSM — прежде всего **стандарт федеративного описания и проектирования метапроектов** с хорошими зачатками governance и change control.

Чтобы он стал надёжной методологической основой Киберплана, необходимо добавить отдельную, формально типизированную **структуру работ W-axis**, полный контур portfolio/programme/project management, planned/forecast/actual semantics, ресурсно-финансовую модель, acceptance/evidence и сквозной **ERBS-контур экономических и натуральных балансов**. При этом ISO 21500-family, PMI, ISO 15288, ISO 19650, SysML v2, ArchiMate и отраслевые стандарты должны оставаться **авторитетными внешними источниками практик**, а OKSM — определять их совместное применение, идентификацию и трассировку.

При такой эволюции корректное определение стандарта будет уже существенно шире сегодняшнего:

> **OKSM — открытый федеративный стандарт моделирования, инженерии и управляемого исполнения метапроектов, связывающий миссию и стратегию с программами и работами, системами и активами, ресурсами и балансами, фактами эксплуатации и доказательствами результата через воспроизводимую цифровую нить.**

Это определение не требует ни утопического предположения о всезнающем плановом центре, ни попытки заменить рынок, государственное управление, инженерные стандарты или юридические процедуры одной программной платформой. Оно превращает Киберплан в то, чем он инженерно может быть наиболее полезен: **систему согласования моделей, решений, работ, ресурсов и обратных связей для очень больших и долгоживущих программ преобразований**.