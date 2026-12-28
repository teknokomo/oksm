# Разработка OKSM с ИИ-агентами

Операционное руководство для человека и ИИ-агентов (OpenCode, Claude Code, Codex, Gemini CLI, Cursor и др.) по безопасной, проверяемой и экономичной разработке стандарта OKSM / ОКСМ. Не заменяет нормативные `docs/00–12`, `schemas/linkml/oksm_core.yaml`, `decisions/` и `validators/validate.py`.

## 1. Принцип: OKSM как исполняемый контракт

1. **Contract-first / SDD:** задача сначала превращается в проверяемый контракт (`task.yaml` → `impact.yaml` → `plan.md`), затем в изменение.
2. **Model-based / LinkML-first:** `schemas/linkml/oksm_core.yaml` — источник классов/слотов/перечислений; производные JSON Schema/SHACL/JSON-LD/RDF генерируются детерминированно.
3. **Validator-driven:** всё, что можно проверить кодом, проверяется кодом (валидатор, тесты, линтеры, secret/PII-сканы, арифметика балансов). LLM не тратит токены на то, что проверяет скрипт.
4. **ADR-driven:** нормативные/breaking изменения проходят через ADR, `CHANGELOG.md` и оценку совместимости.
5. **AI boundaries:** по умолчанию `read` / `analyze` / `propose`. Утверждение baseline, бюджетов, планов, нормативов, тарифов, ADR и юридически значимых документов — только уполномоченная роль/человек.

## 2. Обязательный цикл изменения

```text
Issue/CR
  → read-only preflight (AGENTS.md, Skills, docs, SoT, git status)
  → impact.yaml (affected docs/schema/templates/validators/tests/C-xx, risk, compatibility, human gates)
  → plan.md
  → human approval (high/critical)
  → вертикальный срез: docs → LinkML → производные схемы → templates → validators → tests → examples → ADR/CHANGELOG
  → L1: scripts/agent-guards/verify.py (0 LLM-токенов, блокирующий)
  → L2: независимый семантический ревьюер (review.yaml)
  → L3: независимый контекст/человек (high/critical, baseline, legal/security/C-24)
  → ADR/CR → commit → baseline
```

**Вертикальный срез** обязателен: нельзя считать изменение завершённым после правки только Markdown или только YAML. Если меняется семантика — проверяются все зависимые артефакты.

### Классы риска

| Риск | Примеры | Обязательные роли |
| --- | --- | --- |
| `low` | опечатки, уточнения без семантики, research-очистка | 1 сильный агент + L1 + human PR review |
| `medium` | новый шаблон/уточнение правила без breaking | maker + независимый L2-ревьюер |
| `high` | новые нормативные классы/правила, C-01…C-24, SoT/ID-политика | maker + L2 + доменный ревьюер при необходимости + человек |
| `critical` | baseline, бюджеты/планы/нормативы, breaking-совместимость, legal/security/ПДн, критические модели | maker + отдельный L2/L3 + security/domain review + человек |

## 3. Роли агентов

Роли определены в `.agents/roles/`:

- `.agents/roles/architect.md` — Оркестратор-Архитектор: декомпозиция, impact analysis, план; не утверждает изменения.
- `.agents/roles/implementer.md` — Разработчик-Интегратор: реализует одобренный план, не расширяет scope, не обходит CI.
- `.agents/roles/reviewer.md` — Независимый Ревьюер: семантическое ревью в отдельном контексте, `review.yaml`.
- `.agents/roles/domain-specialist.md` — Доменный Специалист (подключаемый): SysML/ArchiMate/IFC/ГИС/балансы/право и т.п.
- `.agents/roles/security-reviewer.md` — Security/Privacy ревьюер: секреты, ПДн, внешние Skills, permissions, лицензии.
- **Человек-Гейткипер (Standard Steward):** утверждает ADR/baseline/бюджеты/планы/нормативы/critical и принимает ответственность.

Субъект-агент оправдан, когда даёт **изоляцию контекста** или **независимое суждение**. «Агентный театр» (6–10 ролей, пересказывающих один контекст) запрещён. Базовая топология — gated pipeline; один сильный агент + детерминированные проверки используется для low-risk.

## 4. Skills

Канонические Skills репозитория лежат в `.agents/skills/<name>/SKILL.md` (формат Agent Skills). Реализованы P0 (14 Skills) и P1-набор нотаций/методологий (13 Skills), всего 27 Skills:

| Skill | Назначение |
| --- | --- |
| `oksm-core-contract` | Границы полномочий, SoT, вертикальные срезы, обязательные проверки |
| `oksm-impact-analysis` | `impact.yaml`: затронутые артефакты, риск, совместимость, human gates |
| `oksm-sot-identifiers` | SoT по типу факта, canonical ID, ISO/IEC 81346, алиасы, read-model графа |
| `oksm-provenance` | Провенанс чисел/фактов/нормативов, TBD/assumption, запрет выдумывания |
| `linkml-schema-engineering` | LinkML `oksm_core.yaml`, классы/слоты/enum, производные схемы |
| `strictdoc-requirements-traceability` | Требования StrictDoc/ReqIF и сквозная трассировка |
| `oksm-exec-delivery` | OKSM-EXEC: портфель/программа/проект/WBS/Stage Gates/RACI/RAID/приёмка |
| `oksm-balance-modeling` | OKSM-BALANCE: IO/SUT/SAM, натуральные балансы, нормативы, сценарии, residual |
| `oksm-governance-adr-cr` | ADR, Change Request, SemVer, совместимость, CHANGELOG, human gates |
| `oksm-conformance-audit` | Аудит C-01…C-24 и доказательная матрица conformance |
| `oksm-reviewer` | L2-ревью по рубрике, severity, evidence, `review.yaml` |
| `oksm-security-privacy` | Секреты, ПДн, внутренняя кухня, внешние Skills/MCP, лицензии |
| `oksm-ci-verification` | L1-команды, agent-guards, компактный `l1-report.json` |
| `oksm-ieo-overlay` | Экспериментальный EEP-001: неавторитетный слой трактовок/доказательств |

**P1 Skills (нотации, форматы, профили — 13 Skills):**

| Skill | Назначение |
| --- | --- |
| `oksm-l0-l6-decomposition` | Границы L0–L6, оси L/W/T/E, различие PBS/SBS и WBS |
| `oksm-profile-engineering` | Профили территорий/отраслей: совместимость, compliance, маппинги, отсутствие утечки специфики в ядро |
| `sysml-v2-kerml` | SysML v2/KerML: SoS, системы, интерфейсы, версии и трассировка |
| `archimate-modeling` | ArchiMate: стратегия/архитектура, viewpoints, связь с L0–L2 |
| `openbim-ifc-ids-loin` | IFC 4.3, ISO 19650 CDE, IDS 1.0, LOIN; обмен BIM без хранения тяжёлых файлов в Git |
| `citygml-cityjson` | CityGML 3.0 / CityJSON 2.0, LOD, CRS, связь с L3–L4 |
| `ladm-landinfra-postgis` | LADM/ISO 19152-1:2024, LandInfra/InfraGML, PostGIS/GeoPackage, земля и права |
| `bpmn-2-0` | BPMN 2.0: процессы L6, события/роли, связь с требованиями и KPI |
| `rdf-shacl-owl-skos` | RDF/OWL/SKOS/SHACL-проекции и контролируемые словари |
| `prov-o-lineage` | W3C PROV-O и сведения о происхождении данных/расчётов |
| `reqif-interchange` | ReqIF 1.2: обмен требованиями со StrictDoc, roundtrip и сохранение ID/связей |
| `oksm-docs-typst-publishing` | Генерация PDF/презентаций 16:9 через Typst/Touying без подмены SoT |
| `oksm-skill-authoring` | Авторинг/обновление Skills, ролей и evals, безопасность и лицензии |

**P2 (по мере пилотов, пока не создавались):** AAS/IEC 63278, FMI/SSP/OpenModelica, IEC CIM, NeTEx/GTFS/Transmodel, STEP AP242/QIF, LandInfra-расширения и др.

**Правила Skill:** `description` содержит что делает + когда использовать; `SKILL.md` компактный (ориентир 150–300 строк, <5k токенов); подробности/шаблоны — в `references/`/`assets/`; детерминированные операции — в `scripts/`. Progressive disclosure: агент загружает только нужные Skills. Внешние Skills — quarantine, проверка origin/commit/лицензии/scripts/network, фиксация SHA-256; не копировать защищённые тексты ISO/IEC/OMG/Open Group.

P2 Skills добавляются только под конкретные пилотные объекты/задачи. Каталог и версии references синхронизируются с актуальными стандартами через CR/ADR и eval (см. `oksm-skill-authoring`).

## 5. Артефакты задачи

Шаблоны — в `templates/agent/`:

- `templates/agent/task.yaml` — постановка задачи/CR;
- `templates/agent/impact.yaml` — анализ влияния и риска;
- `templates/agent/plan.md` — план изменений и проверок;
- `templates/agent/review.yaml` — отчёт L2/L3-ревьюера;
- `templates/agent/README.md` — как использовать.

Быстро создать каталог задачи `agent-runs/<change-id>/` из шаблонов:

```bash
python3 scripts/agent-guards/new_task.py --change-id TASK-042 \
  --title "Add residual_tolerance to BalanceSheet" --type schema --risk high
```

Для агента достаточно передавать ссылки на `task.yaml`, `impact.yaml`, `plan.md`, diff и `l1-report.json`, а не всю историю чата. В GitHub добавлены `.github/PULL_REQUEST_TEMPLATE.md` и `.github/ISSUE_TEMPLATE/agent-task.yml`.

## 6. L1-проверки и CI

Основная команда перед коммитом/PR:

```bash
python3 scripts/agent-guards/verify.py
```

Она проверяет `AGENTS.md` (компактность, обязательные секции), Skills (frontmatter, имена, описания, ссылки, секреты, скрытый Unicode, бюджет описаний), YAML-шаблоны агента/evals, запускает `validators/validate.py all` и тесты. Флаги: `--static-only` (без запуска тестов/валидатора), `--json-out PATH` (компактный `l1-report.json`).

Дополнительно:

```bash
python3 validators/validate.py standard
python3 validators/validate.py all
python3 -m unittest discover -s tests -v
```

L1 обязателен и блокирует merge; его нельзя обходить `--no-verify` или ослаблением тестов. Логи сжимаются до `l1-report.json`.

## 7. L2/L3 ревью

L2-ревьюер получает только `git diff`, `impact.yaml`, `plan.md`, релевантные ссылки на `docs/` и `l1-report.json`. Рубрика: соответствие задаче/scope, SoT/ID, семантика L0–L6/WBS/PBS/EXEC/BALANCE, provenance, совместимость, conformance evidence, безопасность/лицензии, тесты/валидатор, документация. Severity: `Blocker` / `Critical` / `Major` / `Minor` / `Note`; `Blocker`-`Major` блокируют merge. Формат — `templates/agent/review.yaml`. Ревьюер не переписывает изменение maker’а молча. Для high/critical требуется отдельный контекст/сессия и человек; self-approval запрещён.

## 8. Экономия токенов и контекста

- Короткий `AGENTS.md` (≤150 строк, ориентир 40–100), metadata-first Skills, чтение только релевантных docs/файлов через поиск.
- Детерминированные проверки/генерация/арифметика/поиск — вне LLM; L1-отчёт компактный.
- Передача артефактов файлами (`impact.yaml`, `plan.md`, `review.yaml`, `l1-report.json`), а не длинной историей чата.
- Стабильный префикс инструкций и prompt caching; ленивая загрузка MCP (не подключать «жадные» серверы без необходимости).
- Маршрутизация моделей: сильная — архитектура/семантика/L2-ревью; дешёвая — рутина/извлечение/форматирование. Не понижать тир для critical без eval.
- Субагенты — только для изоляции контекста/независимого суждения; каждый должен окупать стоимость.

## 9. Метрики и eval-набор

Минимальный scorecard: `Requirement coverage`, `Applicable conformance coverage`, `Provenance completeness`, `Deterministic pass rate`, `Blocker/Critical escape`, `False conformance rate`, `Review iterations`, `Cycle time`, `Token/cost per accepted change`, `Human minutes per accepted change`, `Rework share`, `Skill trigger precision/recall`.

Стартовый eval-набор — `.agents/evals/oksm-mvp-evals.yaml` (17 сценариев); его нужно расширить до 20–30 mutation-задач (негативные кейсы: выдуманный норматив, конфликт SoT, смешение WBS/PBS, секрет/ПДн, breaking schema без миграции, запрещённая автономная запись baseline).

## 10. Дорожная карта

- **0–30 дней:** этот контракт, Skills MVP, шаблоны, `agent-guards`, CI L1, 2–3 пилотных изменения ядра/профиля, baseline метрик.
- **31–60 дней:** L2-ревью обязательно для medium+, P1-Skills (уже добавлены базовые нотации/профили — использовать и дополнять по реальным задачам), scaffolding-скрипты (добавлен `new_task.py`), 20–30 eval-задач (стартовый набор расширен до 17), фиксация версий references.
- **61–90+ дней:** P2-Skills только под пилотные объекты, read-only MCP при необходимости, ночной аудит conformance/дрейфа Skills, процедура обновления Skills под OKSM 0.2.0, замер «до/после».
