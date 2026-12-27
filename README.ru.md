# ОКСМ — Омский киберплановый стандарт метапроектов

**OKSM — Omsk Kiberplan Standard for Metaprojects**

**Федеративная модельно-ориентированная инженерия метапроектов и территорий**

Статус: **0.1.0 (draft)** — рабочая версия универсального ядра, выделенная 27.12.2026 из исследования методологии Киберплана и перенесённая в отдельный репозиторий [`teknokomo/oksm`](https://github.com/teknokomo/oksm).

Это **универсальное ядро** (territory-agnostic) для описания и проектирования крупных метапроектов и территорий как федеративной системы систем. Первый профиль — **OMSK-MEA** ([`profiles/omsk/`](profiles/omsk/README.md)); эталонная реализация ведётся в рабочем пространстве Universe Medio (`omsk-meta-core/`).

> Главный вывод исследований 26–27.12.2026: единой готовой методологии «на весь мегаполис» не существует. Профессиональный подход — федеративная композиция открытых доменных стандартов с тонким семантическим ядром (канонические ID + онтология LinkML + граф как read-model + процессы жизненного цикла). OKSM не заменяет ISO/ГОСТ/SysML/IFC/ArchiMate, а определяет, как их согласованно применять.

## Структура репозитория

```text
oksm/
├── README.md, README.ru.md, AGENTS.md, VERSION, CHANGELOG.md
├── docs/                    # нормативные разделы универсального ядра (L0–L6, SoT, ID, governance, conformance, риски)
├── schemas/linkml/oksm_core.yaml
├── templates/               # шаблоны документов и реестров
├── profiles/omsk/           # профиль OMSK-MEA (Омск, российский нормативный слой, пилоты, Киберплан)
├── validators/validate.py   # проверки стандарта/профиля/реализации
├── examples/                # примеры нотаций, ID-политики и provenance
├── tests/                   # тесты стандарта
├── decisions/               # ADR (разделение уровней, ID-политика, версионирование, имя OKSM)
└── research/                # глубокие исследования Gemini/ChatGPT и синтез, ставшие основанием стандарта
```

## Разделение: стандарт, профиль, реализация

| Уровень | Что содержит | Где |
| --- | --- | --- |
| **Ядро стандарта** | Уровни L0–L6, source of truth, ID-политика, комплекс документации, стек/форматы, governance/ИИ, conformance, риски, шаблоны, схемы | этот репозиторий: `docs/` + `schemas/` + `templates/` |
| **Профиль** | Территория/страна/отрасль: нормативы, классификаторы, домены, ссылки на реализацию | `profiles/<name>/` (первый: [`profiles/omsk/`](profiles/omsk/README.md)) |
| **Реализация метапроекта** | Реальные направления, программы, владельцы, требования, ГИС/BIM/STEP-данные, реестры, baseline | отдельный репозиторий/каталог (эталонная реализация: `../universo-medio/omsk-meta-core/`) |

Правило: **никакая специфика территории не попадает в универсальное ядро** — только в профиль. Один метапроект = один профиль + одна/несколько реализаций; стандарт версионируется независимо (SemVer).

## Быстрый старт

```bash
# проверить сам стандарт
python3 validators/validate.py standard

# проверить профиль OMSK-MEA
python3 validators/validate.py profile profiles/omsk

# проверить стандарт и все профили
python3 validators/validate.py all

# запустить тесты стандарта
python3 -m unittest discover -s tests -v

# проверить внешнюю реализацию (когда universo-medio развёрнут рядом с oksm)
python3 validators/validate.py project ../universo-medio/omsk-meta-core --profile profiles/omsk
```

## Версионирование и conformance

- Версия стандарта — [`VERSION`](VERSION); история — [`CHANGELOG.md`](CHANGELOG.md); значимые изменения — через ADR в [`decisions/`](decisions/).
- Профиль объявляет совместимый диапазон ядра (`standard` в `profile.yaml`) и собственную версию.
- Реализация фиксирует версии стандарта/профиля в конфиге и проходит `validators/validate.py project`.
- Обязательные требования и уровни соответствия — [`docs/07-conformance.md`](docs/07-conformance.md).

## Название и история

- Каноническое название: **ОКСМ / OKSM — Омский киберплановый стандарт метапроектов / Omsk Kiberplan Standard for Metaprojects**.
- Полное описание метода: **федеративная модельно-ориентированная инженерия метапроектов и территорий**.
- Историческое рабочее название: Metaproject Engineering Standard (MPS); переименование и выделение в отдельный репозиторий закреплены в [`decisions/ADR-0004-oksm-name-and-standalone-repo.md`](decisions/ADR-0004-oksm-name-and-standalone-repo.md).
- English README: [`README.md`](README.md).

## Основание

Глубокие исследования 26–27.12.2026 (Gemini Deep Research + ChatGPT Deep Research), их сравнение и источники — в [`research/2026-12-27-metropolis-documentation-methodology/`](research/2026-12-27-metropolis-documentation-methodology/README.md) (`gemini-report.md`, `chatgpt-report.md`, `synthesis.md`, `*-sources.json`).

## Связанные документы

- Профиль OMSK-MEA: [`profiles/omsk/README.md`](profiles/omsk/README.md)
- Эталонная реализация (рабочее пространство Universe Medio): `../universo-medio/omsk-meta-core/README.md`
- Инженерный профиль мегамашин (L4–L5, Universe Medio): `../universo-medio/docs/megamachine-engineering.md`
- Инструкции для агентов в этом репозитории: [`AGENTS.md`](AGENTS.md)
