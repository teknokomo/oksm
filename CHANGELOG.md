# Changelog — OKSM / ОКСМ (Omsk Kiberplan Standard for Metaprojects)

Формат: [Semantic Versioning](https://semver.org/lang/ru/). Разделы — Added / Changed / Deprecated / Removed / Fixed / Security.

## [Unreleased]

### Added
- Агентская инфраструктура OKSM: компактный `AGENTS.md` (контракт `read/analyze/propose`, human gates, вертикальные срезы), `CLAUDE.md` (`@AGENTS.md`), `GEMINI.md`, `docs/agent-development.md`.
- 14 MVP Agent Skills в `.agents/skills/` (core contract, impact analysis, SoT/ID, provenance, LinkML, requirements/traceability, OKSM-EXEC, OKSM-BALANCE, governance ADR/CR, conformance audit, reviewer, security/privacy, CI verification, IEO EEP-001), роли в `.agents/roles/`, стартовый eval-набор `.agents/evals/`.
- Шаблоны агентского цикла `templates/agent/{task,impact,plan,review}`, L1-гейт `scripts/agent-guards/verify.py`, адаптер Claude Code `scripts/claude_skills_bridge.py`, CI GitHub Actions `.github/workflows/agent-guards.yml`.
- P1 Agent Skills (13 Skills): `oksm-l0-l6-decomposition`, `oksm-profile-engineering`, `sysml-v2-kerml`, `archimate-modeling`, `openbim-ifc-ids-loin`, `citygml-cityjson`, `ladm-landinfra-postgis`, `bpmn-2-0`, `rdf-shacl-owl-skos`, `prov-o-lineage`, `reqif-interchange`, `oksm-docs-typst-publishing`, `oksm-skill-authoring`; всего 27 Skills.
- Scaffolding `scripts/agent-guards/new_task.py` (task/impact/plan/review в `agent-runs/<id>/`), расширение eval-набора до 17 сценариев и проверка ссылок `expect_skills` в L1-гейте; GitHub PR/issue-шаблоны для агентских задач.
- Публичный каталог `research/` с очищенными исследовательскими приложениями (ненормативно): `research/2026-12-27-oksm-megaprojects-cyberplan-gosplan/` (обоснование docs/10–12, OKSM-EXEC и OKSM-BALANCE) и `research/2026-12-27-suzdal-interpretation-network/` (анализ применимости трактовочной сети, карта для OKSM и связь с EEP-001).
- Нормативный раздел `docs/10-megaprojects-from-idea-to-parts.md`: лестница «от идеи к мельчайшим частям» (включая глобальные метапроекты и базу на Марсе), место мастер-планов/генпланов/ТЭО/BIM/ГИС в OKSM, сравнение с традиционным мастер-планом и ограничения подхода.
- Контур **OKSM-EXEC** — `docs/11-portfolio-programme-project-management.md`: портфель → программа → проект → подпроект → пакет работ → задача/операция, WBS ≠ PBS, типизированные зависимости, вехи/Stage Gates, RACI/RAM, RAID, бюджетные линии, результаты и свидетельства приёмки, семантика `planned`/`baseline`/`forecast`/`actual`/`scenario`/`proposal`, цикл Plan → … → Rebaseline.
- Контур **OKSM-BALANCE** — `docs/12-economic-balances.md`: сквозной контур экономики/ресурсов/балансов без введения уровня L1.5; межотраслевой баланс (затраты–выпуск/SUT/SAM), материальные, энергетические, трудовые, инвестиционные, финансовые, территориальные, транспортные, природно-ресурсные и ценовые балансы; нормативы, сценарии, плановые задания, residual и guardrails.
- ADR-0007 «Контуры управления исполнением (OKSM-EXEC) и балансов (OKSM-BALANCE) в черновике OKSM (0.1.0-draft)».
- Расширение `schemas/linkml/oksm_core.yaml`: классы OKSM-EXEC и OKSM-BALANCE (`Portfolio`, `Project`, `WorkPackage`, `Task`, `StageGate`, `Dependency`, `Deliverable`, `Risk`, `RoleAssignment`, `Kpi`, `Observation`, `BudgetLine`, `VerificationEvidence`, `BalanceSheet`, `BalanceLine`, `ResourceNode`, `NormativeCoeff`, `ScenarioSet`, `BalanceModel`, `PlanTarget`, `ResourceCapacity`, `Constraint`, `PriceIndex`), слоты и перечисления `DependencyType`, `GateDecision`, `RaciRole`, `BalanceType`, `UnitRegime`, `ResourceNodeKind`, `ValueKind`.
- Новые шаблоны: `portfolio-register.yaml`, `wbs-register.yaml`, `stage-gate-checklist.md`, `raci-matrix.yaml`, `balance-sheet.yaml`, `scenario-register.yaml`, `norms-register.yaml`, `plan-targets.yaml`; пример `examples/management-and-balance-example.yaml`.
- Conformance-требования `C-13…C-24` (управление исполнением, семантика значений, воспроизводимость балансов, разделение model/decision, запрет юридической подмены, единицы/классификаторы, ПДн).
- Обновлённые README (EN/RU): презентация OKSM для глобальных метапроектов, таблица соответствия привычных документов, преимущества перед мастер-планом, описание OKSM-EXEC и OKSM-BALANCE.
- Раздел `experimental/` — информационные экспериментальные паттерны расширения (EEP), не входящие в conformance; первый паттерн — `EEP-001 Interpretation and Evidence Overlay (IEO) / Слой трактовок и доказательств`.
- ADR-0006 «Экспериментальные паттерны расширения»: правила регистрации, статусы и порядок вынесения паттернов из experimental.
- Шаблон оформления README (переключатель языков, баннеры, бейджи, раздел разработчиков) и агентские файлы `AGENTS.md` / `CLAUDE.md`.

### Changed
- `docs/00-concepts.md`, `docs/01-levels.md` (оси L/W/T/E и три сквозных контура), `docs/02-source-of-truth.md` (разделение объектной/управленческой/экономической истины, LegalArtifact), `docs/03-identifiers.md` (словарь отношений работ и балансов), `docs/04`, `docs/05`, `docs/06`, `docs/07`, `docs/08`, `docs/09` согласованы с новыми контурами черновика OKSM (0.1.0).
- Валидатор и тесты проверяют новые документы, классы/перечисления схемы, шаблоны и примеры.
- Формулировка разработчиков в README: `Universal Guard (Teknokomo)` (вместо транслитерации).

## [0.1.0] — 2026-12-27

### Added
- Выделено универсальное ядро стандарта из первоначального черновика (27.12.2026).
- Нормативные разделы `docs/00-concepts.md` … `docs/09-risks.md`: уровни L0–L6, source of truth, канонические ID и алиасы, комплекс документации, стек/форматы, governance/ИИ, conformance, пилотный план, риски.
- Профиль OMSK-MEA (`profiles/omsk/` в репозитории `oksm-omsk`): территория, 20 направлений реновации (ссылка на реализацию), российский нормативный слой, пилотные срезы, Киберплан/Universo Platformo.
- Машиночитаемая схема `schemas/linkml/oksm_core.yaml`, шаблоны `templates/`, примеры `examples/`, валидатор `validators/validate.py`, тесты `tests/test_standard.py`.
- ADR-0001 (разделение стандарта/профиля/реализации), ADR-0002 (ID-политика), ADR-0003 (версионирование и conformance), ADR-0004 (имя OKSM / ОКСМ и отдельный репозиторий).
- Двуязычный README: `README.md` (English) и `README.ru.md` (русский).

### Fixed
- QA 27.12.2026: пример provenance в `docs/03-identifiers.md` приведён к слотам LinkML (`provenance_status`/`provenance_source_ref`); убрана привязка к омскому профилю из `docs/00-concepts.md`; актуализированы ссылки в README реализации и корневом README.

### Changed
- Стандарт получил официальное имя **OKSM / ОКСМ — Omsk Kiberplan Standard for Metaprojects / Омский киберплановый стандарт метапроектов**; историческое имя Metaproject Engineering Standard (MPS) сохранено в истории.
- Схема переименована: `schemas/linkml/metaproject_core.yaml` → `schemas/linkml/oksm_core.yaml`, id/prefix приведены к `oksm`.
- Стандарт выделен в отдельный репозиторий [`teknokomo/oksm`](https://github.com/teknokomo/oksm).
- Валидатор и тесты переведены на автономный репозиторий: `all` проверяет стандарт и профили; проверка реализации — отдельной командой `project <path> --profile profiles/<name>`.
- Омская работа по стандарту (профиль OMSK-MEA, эталонная реализация `omsk-meta-core/`) вынесена в отдельный репозиторий [`teknokomo/oksm-omsk`](https://github.com/teknokomo/oksm-omsk); в `oksm` осталось только универсальное ядро и `profiles/README.md` с перечнем профилей (ADR-0005).
