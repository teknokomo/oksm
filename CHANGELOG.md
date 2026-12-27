# Changelog — OKSM / ОКСМ (Omsk Kiberplan Standard for Metaprojects)

Формат: [Semantic Versioning](https://semver.org/lang/ru/). Разделы — Added / Changed / Deprecated / Removed / Fixed / Security.

## [Unreleased]

### Changed
- Материалы исследований и сырые отчёты глубоких исследований вынесены из репозиториев стандарта/профиля/реализации по умолчанию в локальное рабочее пространство Universe Medio (`docs/research/`); в `oksm` и `oksm-omsk` остаются только стандарт, профиль и реализация.

## [0.1.0] — 2026-12-27

### Added
- Выделено универсальное ядро стандарта из первоначального черновика (27.12.2026), созданного по итогам исследований Gemini и ChatGPT (материалы исследований позже вынесены в Universe Medio, `docs/research/`).
- Нормативные разделы `docs/00-concepts.md` … `docs/09-risks.md`: уровни L0–L6, source of truth, канонические ID и алиасы, комплекс документации, стек/форматы, governance/ИИ, conformance, пилотный план, риски.
- Профиль OMSK-MEA (`profiles/omsk/` в репозитории `oksm-omsk`): территория, 20 направлений реновации (ссылка на реализацию), российский нормативный слой, пилотные срезы, Киберплан/Universo Platformo.
- Машиночитаемая схема `schemas/linkml/oksm_core.yaml`, шаблоны `templates/`, примеры `examples/`, валидатор `validators/validate.py`, тесты `tests/test_standard.py`.
- ADR-0001 (разделение стандарта/профиля/реализации), ADR-0002 (ID-политика), ADR-0003 (версионирование и conformance), ADR-0004 (имя OKSM / ОКСМ и отдельный репозиторий).
- Исследования-основание позже вынесены из репозиториев стандарта в локальное рабочее пространство Universe Medio (`docs/research/`).
- Двуязычный README: `README.md` (English) и `README.ru.md` (русский).

### Fixed
- QA 27.12.2026: пример provenance в `docs/03-identifiers.md` приведён к слотам LinkML (`provenance_status`/`provenance_source_ref`); убрана привязка к омскому профилю из `docs/00-concepts.md`; актуализированы ссылки в исследованиях, README реализации и корневом README.

### Changed
- Стандарт получил официальное имя **OKSM / ОКСМ — Omsk Kiberplan Standard for Metaprojects / Омский киберплановый стандарт метапроектов**; историческое имя Metaproject Engineering Standard (MPS) сохранено в истории.
- Схема переименована: `schemas/linkml/metaproject_core.yaml` → `schemas/linkml/oksm_core.yaml`, id/prefix приведены к `oksm`.
- Стандарт выделен в отдельный репозиторий [`teknokomo/oksm`](https://github.com/teknokomo/oksm); реализация `omsk-meta-core/` остаётся в репозитории Universe Medio.
- Валидатор и тесты переведены на автономный репозиторий: `all` проверяет стандарт и профили; проверка реализации — отдельной командой `project <path> --profile profiles/<name>`.
- Омская работа по стандарту (профиль OMSK-MEA, эталонная реализация `omsk-meta-core/`) вынесена в отдельный репозиторий [`teknokomo/oksm-omsk`](https://github.com/teknokomo/oksm-omsk); в `oksm` осталось только универсальное ядро и `profiles/README.md` с перечнем профилей (ADR-0005). Материалы исследований позже вынесены в Universe Medio (`docs/research/`).
- В репозитории Universe Medio оставлен указатель `docs/metaproject-engineering.md` и обновлены ссылки на стандарт.
