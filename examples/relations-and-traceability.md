# Словарь отношений и пример трассируемости

```text
Goal —decomposesTo→ Direction —realizedBy→ Programme —delivers→ System
Programme —consumes→ BudgetEnvelope —scheduledBy→ Milestone —governedBy→ Organisation
System —satisfies→ Requirement —comprises→ Asset —interfacesWith→ System —occupies→ SpatialObject
Asset —representedBy→ IFC / STEP / AAS / GIS resource —classifiedAs→ ClassificationCode —maintainedBy→ Organisation
Requirement —verifiedBy→ VerificationEvidence —locatedIn→ SpatialObject / LandParcel
```

Пример цепочки:

| Уровень | Сущность | Canonical ID | Источник истины |
| --- | --- | --- | --- |
| L0 | Цель | `demo:goal:example` | ArchiMate/StrictDoc |
| L1 | Направление | `demo:direction:example` | ArchiMate/LinkML |
| L2 | Программа | `demo:programme:example` | SysML v2/LinkML |
| L3 | Система | `demo:system:example` | SysML v2 |
| L4 | Актив/здание | `demo:asset:example` | IFC/CDE |
| L5 | Компонент/материал | `demo:part:example` | STEP/LinkML |
| Проверка | Требование/испытание | `demo:requirement:example` | StrictDoc/VerificationEvidence |

Трассировка и матрица строятся запросом к графу/реестру по canonical_id; ссылки на BIM/ГИС/STEP-артефакты даются через манифесты/алиасы.
