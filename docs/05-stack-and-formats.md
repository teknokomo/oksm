# 05. Стек, инструменты и форматы обмена

Версии инструментов и стандартов в профилях и реализациях могут расходиться и быстро меняться. Правило: **проверять по первоисточникам и пиннить проверенные версии в ADR профиля/реализации**; не считать приведённые ниже варианты единственно верными.

## Основной стек (кандидаты)

| Слой | Основной выбор | Резерв / дополнение |
| --- | --- | --- |
| Процессы ЖЦ | ISO/IEC/IEEE 15288:2023 (национальный аналог — в профиле), ISO 21839/21841, ISO 19650 (CDE/BIM), ISO 21500:2021 (в РФ — ГОСТ Р ИСО 21500-2023), ISO 21502:2020 (ГОСТ Р ИСО 21502-2024), ISO 21503/21504/21505 | Упрощённый Stage-Gate + GitFlow/ADR; ГОСТ Р 54869–54871 в профиле РФ |
| Управление портфелем, программами, проектами и WBS | PMIS/проектная система как SoT (на старте — версионируемые Git-реестры YAML/CSV + open-format экспорт), PMBOK (актуальная редакция, tailoring/домены), ISO 21500/21502/21503/21504/21505 | OpenProject/ProjectLibre/Гантт-совместимые инструменты; Jira/YouGile/аналоги как внешний SoT; Graph-проекция связей работ с L2–L5 |
| Экономика, ресурсы и балансы | Python/R/Julia (pandas/polars, PyMRIO/IO-пакеты, SciPy/PuLP/HiGHS, статистические пакеты); внешние CGE, системная динамика, OpenModelica/FMI, оптимизаторы; версионируемые наборы данных (CSV/Parquet/JSON-LD) | Электронные таблицы только как импорт/экспорт; специализированные отраслевые модели (энергетика, транспорт, вода) как доменные SoT |
| Стратегия, направления, программы | ArchiMate (проверить 3.2/4), Archi, LinkML-реестры | Прямое описание в LinkML YAML + D2 |
| Системная инженерия / SoS | SysML v2 + KerML, OpenSysML CLI/OpenMBEE, Eclipse SysON; IDE Sensmetry Syside | Eclipse Capella (Arcadia), OPM/OPCloud (ранний концепт) |
| Требования и docs-as-code | StrictDoc (ReqIF), Quarto/Typst/Zensical (или MkDocs/Sphinx), Mermaid/D2/PlantUML | Sphinx-Needs, Doorstop, Pandoc/LibreOffice |
| Онтология и семантика | LinkML (YAML-first), JSON Schema/SHACL, RDF/OWL/JSON-LD; Apache Jena / Eclipse RDF4J, Protégé/WebProtégé | Ручные JSON Schema; ограниченный OWL-профиль |
| Граф и аналитика | LadybugDB (openCypher, MIT; проверить зрелость/бенчмарки), DuckDB/Parquet | Neo4j Community (GPLv3), PostgreSQL + графовый слой |
| BIM / строительство | IFC 4.3 (ISO 16739-1:2024), ISO 19650 CDE, IDS, LOIN; IfcOpenShell/Bonsai, FreeCAD BIM | Коммерческие BIM-редакторы как внешние клиенты |
| ГИС / территория / кадастр | PostGIS, QGIS, GeoServer, CityGML 3.0/CityJSON, LandInfra/InfraGML, 3DCityDB, CesiumJS + 3D Tiles/glTF, LADM | Отдельный spatial lakehouse; статический GeoPackage |
| Машины, оборудование, производство | STEP AP242, AAS/IEC 63278 (Eclipse BaSyx), InvenTree (EBOM), ERPNext (MBOM/MRP), FMI 3.0/SSP 2.0, OpenModelica, FreeCAD/CadQuery/build123d | Коммерческий PLM (NX/Teamcenter, CATIA) при выходе на заводскую РКД |
| Энергетика / транспорт | IEC CIM, NeTEx/GTFS/Transmodel, профильные симуляторы | Отраслевые системы заказчиков/эксплуатантов |
| Документация и презентации | docs-as-code: Typst/Quarto/Zensical/MkDocs/Sphinx; в конкретном репозитории — единый утверждённый пайплайн | Sphinx; PDF/A через Typst/Quarto |
| Хранение тяжёлых данных | Self-hosted S3 (не MinIO CE с истёкшей поддержкой — проверить), CDE, DVC → lakeFS | Git LFS на старте |
| Интеграция и ИИ | Python + TypeScript + Git + CI, OpenCode (Skills + MCP, GraphRAG) | API gateway/event bus при эксплуатации; контракты read/analyze/propose для агентов |

## Семантика, единицы и балансовые форматы

- Для онтологии — LinkML (YAML-first) с генерацией JSON Schema/SHACL/Pydantic; OWL — для вывода связей/таксономий, SHACL — для валидации обязательных полей, единиц и provenance (открытый/закрытый мир различаются).
- Для provenance — PROV-O (или эквивалент, совместимый с полями `Provenance` в ядре); для классификаторов — SKOS; для единиц измерения — QUDT/UCUM или явные единицы профиля с маппингом; для финансовых фактов — ISO 4217.
- Балансовые данные: таблицы «затраты–выпуск»/SUT/SAM, натуральные балансы, нормативы, сценарии и результаты — в открытых табличных форматах (CSV/Parquet/JSON-LD) с хешами, версией модели, периодами и владельцем; расчётные артефакты воспроизводимы из кода/ноутбука/контейнера и ссылаются на входные данные.
- Внешние солверы и макромодели подключаются по контракту (вход/выход/версия/лицензия/допущения); OKSM не переносит их математику в ядро и не требует одного инструмента.

## Форматы обмена

ReqIF 1.2, IFC 4.3/STEP AP242 (ISO 10303-242), QIF, AASX, FMI 3.0/SSP 2.0, CityGML 3.0/CityJSON, LandInfra/InfraGML, GeoPackage/GeoJSON, RDF/JSON-LD, openCypher/Parquet, glTF 2.0/OGC 3D Tiles 1.1. Для каждого exchange use case — описание по ISO 29481 (IDM): цель, участники, требования к обмену, проверки.

## Принцип разделения ответственности

IFC — геометрия и данные здания; ГИС — пространственная истина; STEP — изделие; SysML v2 — архитектура и интерфейсы; ERP/PLM — транзакции и бюджеты; PMIS — проекты, WBS, задачи, расписание, Stage Gates и RAID; балансовые модели — нормативы, сценарии и расчёты; граф — идентичность и отношения. Никакая база не заменяет остальные.

## Машиночитаемое ядро

Схема типов/отношений/статусов — [`../schemas/linkml/oksm_core.yaml`](../schemas/linkml/oksm_core.yaml); в ней выделены базовые классы L0–L6, контур управления исполнением (OKSM-EXEC: `Portfolio`, `Project`, `WorkPackage`, `Task`, `StageGate`, `Dependency`, `Deliverable`, `Risk`, `RoleAssignment`, `Kpi`, `BudgetLine`, `VerificationEvidence`) и контур балансов (OKSM-BALANCE: `BalanceSheet`, `BalanceLine`, `ResourceNode`, `NormativeCoeff`, `ScenarioSet`, `BalanceModel`, `PlanTarget`, `ResourceCapacity`, `Constraint`, `PriceIndex`). Профили расширяют её, не меняя смысл базовых классов; реализация валидирует свои реестры по схеме/валидатору. Полные требования — `07-conformance.md`, детали контуров — `11` и `12`.
