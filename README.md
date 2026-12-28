🇬🇧 **English** | 🇷🇺 [Русский](README.ru.md)

[![Version](https://img.shields.io/badge/version-0.1.0--alpha-blue)](VERSION)
[![License: Omsk Open License](https://img.shields.io/badge/license-Omsk%20Open%20License-green)](LICENSE.md)

![Teknokomo — 73rd Meridian](docs/assets/teknokomo-om73-en.jpg)

## Developers

Developed by [Universal Guard (Teknokomo)](https://universo.pro/). Author: Vladimir Levadny.

Made with the support of the [73rd Meridian Consortium](https://om73.ru).

# OKSM — Omsk Kiberplan Standard for Metaprojects

**ОКСМ — Омский киберплановый стандарт метапроектов**

**Federated Model-Based Engineering and Managed Delivery of Metaprojects and Territories**

Status: **0.1.0 Alpha (2026-12-28)**.

OKSM is an open, territory-agnostic standard for **modeling, engineering and managed delivery of metaprojects of any scale** — from a single idea to the smallest parts, operations and feedback loops. It combines a system model, a work model, governance, an economic/resource model, an evidence model and a digital thread into a federated System of Systems. Territory-specific profiles and implementations live in separate repositories; the first profile is **OMSK-MEA** in [`teknokomo/oksm-omsk`](https://github.com/teknokomo/oksm-omsk) (`profiles/omsk/`, with the reference implementation `omsk-meta-core/`).

> Design principle: there is no single ready-made methodology for an entire metropolis or megaproject. The professional approach is a federated composition of open domain standards around a thin semantic core (canonical IDs + LinkML ontology + graph as a read-model + lifecycle processes). OKSM does not replace ISO/GOST/SysML/IFC/ArchiMate/PMIS/ERP — it defines how to apply them consistently, where the source of truth is, and how work, resources, requirements and evidence stay connected.

## From one idea to the smallest parts

OKSM turns a bold idea — **“create a planetary agglomeration of the future”**, **“build a research base on Mars”**, **“transform a region or an industry”** — into an executable, traceable ladder without losing coherence on any step:

> **One idea → mission and boundaries → direction domains → programmes and systems of systems → systems and territories → assets and facilities → components, materials and processes → operations, events and feedback.**

Every step has an owner, a source of truth (SoT), requirements, resources, versions and evidence; the steps are connected by canonical IDs and a generated digital-thread graph. You do not need to model “everything at once”: OKSM is use-case-driven and grows by vertical slices, while the ontology and traceability remain consistent across scales.

| Level | What it defines | Example: planetary agglomeration | Example: Mars base |
| --- | --- | --- | --- |
| **L0 — Mission / Constitution** | Why, for whom, values, boundaries, success criteria | Mission of long-term sustainable settlement and a new way of life | Mission of autonomous presence and research on Mars |
| **L1 — Direction Domains** | Portfolios, directions, owners, KPIs, resource envelopes | Territory, energy, transport, water, ecology, economy, culture, governance | Life support, energy, ISRU production, communications, transport, construction, health |
| **L2 — Programmes / SoS** | Major programmes and systems of systems | Energy system, transport backbone, water-green framework, production clusters | Base programme: power module, habitat/lab module, ISRU complex, landing/transport complex |
| **L3 — Systems / Territories / Facilities** | Territories, networks, complexes, institutions, subsystems | Districts/clusters, trunk networks, hubs, public centres | Landing complex, power grid, habitat modules, radiation protection, laboratories |
| **L4 — Assets / Buildings / Equipment** | Buildings, structures, machines, equipment, vehicles | Residential and public buildings, stations, bridges, boilers, vehicles | Habitat modules, airlocks, rovers, reactors, ISRU plants, drilling rigs |
| **L5 — Components / Materials / Operations** | Parts, assemblies, materials, processes, regulations | Building materials, structures, equipment, energy units, processes | Materials, components, fuel cells, repair procedures, production chains |
| **L6 — Operations / Actors / Events** | Operations, organisations, roles, events, telemetry, incidents | City services, network operation, events, resident feedback | Crew, operating procedures, telemetry, incidents, rotations, maintenance |

At each level OKSM uses the relevant domain standards (ArchiMate, SysML v2, StrictDoc, LinkML, GIS/CityGML/LADM, IFC/ISO 19650, STEP/AAS, BPMN, FMI/SSP, etc.), while defining how they are federated, where the authoritative source lives and how changes propagate through the traceable graph.

## More than a master plan: how familiar documents fit

OKSM does not discard traditional planning documents — it gives each of them a level, an owner, a source of truth, links and a lifecycle.

| Familiar entity | OKSM level(s) | Role in OKSM / authoritative source |
| --- | --- | --- |
| Strategy of socio-economic development, mission | L0–L1 | Goals, values, directions, KPIs; strategy repository + ArchiMate + StrictDoc |
| City/region **master plan** | L0–L3 (integrating viewpoint) | Links strategy, anchor programmes and space; assembled over the SoT of strategy, programmes and GIS rather than a standalone PDF |
| **General plan**, territorial planning scheme, zoning | L2–L3 | Spatial truth, restrictions, land/rights; official GIS/ISOGD/legal documents + PostGIS/LADM |
| Sectoral/state/target programme, renovation programme | L1–L2 + work model | Portfolio/programme register, WBS, budgets, milestones, risks, KPIs |
| Investment project, feasibility study (FS) | L2–L4 + work model | Business case, budget, schedule, risks, requirements; PMIS/finance + evidence package |
| Territory planning project (PPT), land surveying | L3 | Detailed boundaries, red lines, development parameters; legal documentation + GIS/CAD/IFC |
| BIM model, IFC/IDS | L4 | Geometry and asset data; CDE per ISO 19650, IFC 4.3 + IDS + LOIN |
| Asset/equipment registry, AAS, GIS model | L3–L6 | Canonical identity, spatial and operational truth; asset registry/AAS, PostGIS/CityGML, ERP/MES |
| Norms, standards, requirements | Cross-cutting | Constraints and acceptance criteria; StrictDoc/ReqIF, standards register |

### Why OKSM is stronger than a standalone master plan

| Dimension | Traditional master plan / general plan | OKSM as a federated standard |
| --- | --- | --- |
| Nature | Static document/PDF set updated periodically | Living federation of models, registries and links with versioning and baselines |
| Coherence | Strategy, territory, economy, BIM and operations often live apart | End-to-end L0→L6 ladder + cross-cutting contours (IDs/graph, execution, balances, requirements, changes) |
| Traceability | Hard to prove which construction implements which goal or budget line | Canonical IDs and digital thread: goal → direction → programme → project/work package → requirement → system → asset → operation |
| Interfaces | Coordinated through meetings and scattered files | Explicit SoS interfaces, interface control documents, SysML v2/LinkML contracts |
| Change management | Manual coordination, lost versions and links | ADR/change request, graph-based impact analysis, immutable baselines, provenance |
| Delivery and resources | Schedule/budget often disconnected from the model | Portfolio → project → WBS → tasks → deliverables → acceptance; budgets and balances tied to programmes |
| Digital twin | Isolated 3D scenes without requirements or lifecycle | Use-case-driven twins over a shared ID/graph core, grown in slices |
| AI support | Search over PDFs with high hallucination risk | GraphRAG and contract-bound agents working over approved snapshots with provenance and human-in-the-loop |
| Reuse | Every city/project starts from a custom template | Portable core (`oksm`), reusable profiles/templates, swappable territorial profiles (`oksm-omsk`) |
| Legal validity | Approved according to regulations | Legal documents and expertise remain in their own authoritative domain; OKSM links to them and never substitutes them |

**Honest limitations:** OKSM requires more up-front discipline and competencies than a presentation master plan; it does not replace urban-planning law, state expertise, procurement rules or approved legal documents; and it is not a “digital twin of everything at once” — start with anchor directions and vertical slices.

## More than design: delivery management and planning balances

OKSM is **not only a design standard**. The current alpha release (0.1.0) includes two normative contours while keeping the core compact:

### OKSM-EXEC — portfolio, programme, project, WBS and task management

- Hierarchy: **portfolio → programme → project → subproject → work package → task/operation**; every element has a canonical ID, owner, status, parent and traceable links.
- **WBS is separated from the object hierarchy L0–L6 (PBS/SBS):** one L3 system can be delivered by several projects and work packages; one project can affect L3–L5 objects. Links are typed: `delivers`, `affects`, `satisfies`, `verifiedBy`.
- Typed dependencies (`FS`/`SS`/`FF`/`SF` + lag), milestones and **Stage Gates** with entry/exit criteria and decisions, baselines and change requests.
- **RACI/RAM** role assignments (roles/organisations only — no personal data in the open graph), separation of sponsor/curator and project manager, PMO functions.
- **RAID** register (risks, assumptions, issues, dependencies), budget lines, deliverables, acceptance criteria and **verification evidence**.
- Explicit value semantics: `planned`, `baseline`, `forecast`, `actual`, `scenario`, `proposal` cannot be confused; the control loop is **Plan → Authorize → Execute → Observe → Compare → Diagnose → Propose → Decide → Rebaseline**.
- Full model: [`docs/11-portfolio-programme-project-management.md`](docs/11-portfolio-programme-project-management.md), schema classes `Portfolio`, `Project`, `WorkPackage`, `Task`, `StageGate`, `Dependency`, `Deliverable`, `Risk`, `RoleAssignment`, `Kpi`, `Observation`, `BudgetLine`, `VerificationEvidence`, templates `portfolio-register.yaml`, `wbs-register.yaml`, `stage-gate-checklist.md`, `raci-matrix.yaml`.

### OKSM-BALANCE — economy, resources and planning balances

- **Cross-cutting contour, not a new level L1.5:** balances appear at every level (interindustry at L1–L2, district energy/water at L3, material/labour at L4–L5, flows at L6).
- Covers **interindustry balance (input–output / Leontief, SUT/SAM)**, material/product, energy, water, labour, investment/financial, territorial/land, transport, natural-resource/ecological and price/tariff balances; norms and coefficients; scenarios and assumptions; plan targets.
- **Federation of models:** IO/SUT, CGE, system dynamics, optimization and sector models remain authoritative domain models; OKSM links their inputs, versions, scenarios, normative coefficients, results and constraints to programmes, projects, assets and decisions.
- **Guardrails:** every number has provenance; forecasts carry ranges/scenarios; residuals are preserved and analysed rather than forced to zero; `ModelResult` never automatically becomes `PlanCommitment`/baseline without a `Decision`; critical models pass independent verification; human-in-the-loop for plans, budgets, tariffs and norms.
- Full model: [`docs/12-economic-balances.md`](docs/12-economic-balances.md), schema classes `BalanceSheet`, `BalanceLine`, `ResourceNode`, `NormativeCoeff`, `ScenarioSet`, `BalanceModel`, `PlanTarget`, `ResourceCapacity`, `Constraint`, `PriceIndex`, templates `balance-sheet.yaml`, `scenario-register.yaml`, `norms-register.yaml`, `plan-targets.yaml`.

Conformance requirements `C-01…C-24` in [`docs/07-conformance.md`](docs/07-conformance.md) cover the design core plus work management and balances. AI agents may `read`, `analyze` and `propose`; they never autonomously change `approved`/`baseline`, budgets, plans, tariffs or critically approved data.

## Standard, profile, implementation

| Level | Content | Location |
| --- | --- | --- |
| **Standard core** | Levels L0–L6, source of truth, ID policy, delivery/portfolio model, balances contour, documentation baseline, stack/formats, governance/AI, conformance, risks, templates, schemas | this repository: `docs/` + `schemas/` + `templates/` |
| **Profile** | Territory/country/industry specifics: regulations, classifiers, domains, implementation links | separate repository: first [`teknokomo/oksm-omsk`](https://github.com/teknokomo/oksm-omsk) → `profiles/omsk/` (OMSK-MEA) |
| **Metaproject implementation** | Real directions, programmes, projects, WBS, owners, requirements, balances, GIS/BIM/STEP data, registries, baseline | [`teknokomo/oksm-omsk`](https://github.com/teknokomo/oksm-omsk) → `omsk-meta-core/` |

Rule: **no territory-specific content enters the universal core** — only profiles contain it. One metaproject = one profile + one or more implementations; the standard is versioned independently with SemVer.

## Repository structure

```text
oksm/
├── README.md, README.ru.md, AGENTS.md, CLAUDE.md, LICENSE.md, LICENSE-RU.md, VERSION, CHANGELOG.md
├── docs/                    # normative sections: concepts, L0–L6, SoT, IDs, baseline, stack, governance, conformance, roadmap, risks, megaprojects, OKSM-EXEC, OKSM-BALANCE
├── schemas/linkml/oksm_core.yaml
├── templates/               # document, registry, WBS, Stage Gate, RACI, balance, scenario and norm templates
├── profiles/README.md       # where territory profiles live (first: OMSK-MEA in oksm-omsk)
├── validators/validate.py   # standard/profile/implementation checks
├── scripts/agent-guards/    # L1 gates for AI-agent development (verify.py)
├── .agents/                 # portable Agent Skills, role contracts and eval starters
├── templates/agent/         # task / impact / plan / review templates for agent workflow
├── examples/                # example notations, ID/provenance, delivery and balance fragments
├── research/                # non-normative research annexes: methodology basis, reviews, sources
├── experimental/            # informative Experimental Extension Patterns (not part of conformance)
├── tests/                   # standard tests
└── decisions/               # ADRs (separation, ID policy, versioning, OKSM name, territory repositories, experimental patterns, execution/balance overlays)
```

## Quick start

```bash
# validate the standard itself
python3 validators/validate.py standard

# validate the standard and all profiles available in this checkout
python3 validators/validate.py all

# run the standard test suite
python3 -m unittest discover -s tests -v

# validate an external profile/implementation (with oksm-omsk checked out next to oksm)
python3 validators/validate.py profile ../oksm-omsk/profiles/omsk
python3 validators/validate.py project ../oksm-omsk/omsk-meta-core --profile ../oksm-omsk/profiles/omsk
```

## Versioning and conformance

- Standard version — [`VERSION`](VERSION); history — [`CHANGELOG.md`](CHANGELOG.md); significant changes go through ADRs in [`decisions/`](decisions/).
- A profile declares the compatible core range (`standard` in `profile.yaml`) and its own version.
- An implementation pins the standard/profile versions in its config and passes `validators/validate.py project`.
- Mandatory requirements and conformance levels — [`docs/07-conformance.md`](docs/07-conformance.md).

## Name and history

- Canonical name: **OKSM / ОКСМ — Omsk Kiberplan Standard for Metaprojects / Омский киберплановый стандарт метапроектов**.
- Full method descriptor: **Federated Model-Based Engineering and Managed Delivery of Metaprojects and Territories**.
- Historical working name: Metaproject Engineering Standard (MPS); renamed and moved to the standalone repository by [`decisions/ADR-0004-oksm-name-and-standalone-repo.md`](decisions/ADR-0004-oksm-name-and-standalone-repo.md).
- Separation of territory-specific work into `oksm-omsk` is recorded in [`decisions/ADR-0005-territory-repositories.md`](decisions/ADR-0005-territory-repositories.md).
- Execution and balance contours (0.1.0 alpha) are recorded in [`decisions/ADR-0007-execution-and-balance-overlays.md`](decisions/ADR-0007-execution-and-balance-overlays.md).
- Russian README: [`README.ru.md`](README.ru.md).

## Experimental extension patterns

The [`experimental/`](experimental/README.md) directory contains **Experimental Extension Patterns (EEP)** — informative, non-normative architectural patterns that have not yet passed formalization and a pilot. They are **not part of OKSM conformance** and do not change `docs/00–12`, `schemas/linkml/oksm_core.yaml` or `validate.py standard`; see [`decisions/ADR-0006-experimental-extension-patterns.md`](decisions/ADR-0006-experimental-extension-patterns.md).

- [EEP-001 — Interpretation and Evidence Overlay (IEO) / Слой трактовок и доказательств](experimental/eep-001-interpretation-evidence-overlay/README.md) — experimental pattern for a non-authoritative interpretation/evidence layer over SoT (a technical basis for a «трактовочная сеть»).

## Related documents

- From idea to parts and master plans: [`docs/10-megaprojects-from-idea-to-parts.md`](docs/10-megaprojects-from-idea-to-parts.md)
- OKSM-EXEC — portfolio, programme, project and WBS management: [`docs/11-portfolio-programme-project-management.md`](docs/11-portfolio-programme-project-management.md)
- OKSM-BALANCE — economy, resources and planning balances: [`docs/12-economic-balances.md`](docs/12-economic-balances.md)
- OMSK-MEA profile and reference implementation: [`teknokomo/oksm-omsk`](https://github.com/teknokomo/oksm-omsk)
- Profile directory guide: [`profiles/README.md`](profiles/README.md)
- AI-agent development guide and contract: [`docs/agent-development.md`](docs/agent-development.md), [`.agents/README.md`](.agents/README.md)
- Research annexes (non-normative): [`research/README.md`](research/README.md)
- Experimental extension patterns (informative): [`experimental/README.md`](experimental/README.md)
- Agent instructions: [`AGENTS.md`](AGENTS.md) / [`CLAUDE.md`](CLAUDE.md)
- License: [`LICENSE.md`](LICENSE.md) (English) / [`LICENSE-RU.md`](LICENSE-RU.md) (Russian)
