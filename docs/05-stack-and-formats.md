# 05. Стек, инструменты и форматы обмена

Версии инструментов и стандартов в исследованиях и профилях могут расходиться и быстро меняться. Правило: **проверять по первоисточникам и пиннить проверенные версии в ADR профиля/реализации**; не считать приведённые ниже варианты единственно верными.

## Основной стек (кандидаты)

| Слой | Основной выбор | Резерв / дополнение |
| --- | --- | --- |
| Процессы ЖЦ | ISO/IEC/IEEE 15288:2023 (национальный аналог — в профиле), ISO 21839/21841, ISO 19650 (CDE/BIM), ISO 21500/21502 | Упрощённый Stage-Gate + GitFlow/ADR |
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
| Интеграция и ИИ | Python + TypeScript + Git + CI, OpenCode (Skills + MCP, GraphRAG) | API gateway/event bus при эксплуатации |

## Форматы обмена

ReqIF 1.2, IFC 4.3/STEP AP242 (ISO 10303-242), QIF, AASX, FMI 3.0/SSP 2.0, CityGML 3.0/CityJSON, LandInfra/InfraGML, GeoPackage/GeoJSON, RDF/JSON-LD, openCypher/Parquet, glTF 2.0/OGC 3D Tiles 1.1. Для каждого exchange use case — описание по ISO 29481 (IDM): цель, участники, требования к обмену, проверки.

## Принцип разделения ответственности

IFC — геометрия и данные здания; ГИС — пространственная истина; STEP — изделие; SysML v2 — архитектура и интерфейсы; ERP/PLM — транзакции; граф — идентичность и отношения. Никакая база не заменяет остальные.

## Машиночитаемое ядро

Схема типов/отношений/статусов — [`../schemas/linkml/oksm_core.yaml`](../schemas/linkml/oksm_core.yaml). Профили расширяют её, не меняя смысл базовых классов; реализация валидирует свои реестры по схеме/валидатору.
