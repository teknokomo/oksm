# OKSM — Omsk Kiberplan Standard for Metaprojects

**ОКСМ — Омский киберплановый стандарт метапроектов**

**Federated Model-Based Engineering of Metaprojects and Territories**

Status: **0.1.0 (draft)** — working version of the universal core, extracted on 2026-12-27 and moved into the standalone repository [`teknokomo/oksm`](https://github.com/teknokomo/oksm).

This is the **territory-agnostic core** for describing and designing large metaprojects and territories as a federated System of Systems. Territory-specific profiles and implementations live in separate repositories; the first profile is **OMSK-MEA** in [`teknokomo/oksm-omsk`](https://github.com/teknokomo/oksm-omsk) (`profiles/omsk/`, with the reference implementation `omsk-meta-core/` and the founding research).

> Core finding of the 26–27 December 2026 research: there is no single ready-made methodology for an entire metropolis. The professional approach is a federated composition of open domain standards with a thin semantic core (canonical IDs + LinkML ontology + graph as a read-model + lifecycle processes). OKSM does not replace ISO/GOST/SysML/IFC/ArchiMate; it defines how to apply them consistently.

## Repository structure

```text
oksm/
├── README.md, README.ru.md, AGENTS.md, VERSION, CHANGELOG.md
├── docs/                    # normative sections of the universal core (L0–L6, SoT, IDs, governance, conformance, risks)
├── schemas/linkml/oksm_core.yaml
├── templates/               # document and registry templates
├── profiles/README.md       # where territory profiles live (first: OMSK-MEA in oksm-omsk)
├── validators/validate.py   # standard/profile/implementation checks
├── examples/                # example notations and ID/provenance fragments
├── tests/                   # standard tests
└── decisions/               # ADRs (separation, ID policy, versioning, OKSM name, territory repositories)
```

## Standard, profile, implementation

| Level | Content | Location |
| --- | --- | --- |
| **Standard core** | Levels L0–L6, source of truth, ID policy, documentation baseline, stack/formats, governance/AI, conformance, risks, templates, schemas | this repository: `docs/` + `schemas/` + `templates/` |
| **Profile** | Territory/country/industry specifics: regulations, classifiers, domains, implementation links | separate repository: first [`teknokomo/oksm-omsk`](https://github.com/teknokomo/oksm-omsk) → `profiles/omsk/` (OMSK-MEA) |
| **Metaproject implementation** | Real directions, programmes, owners, requirements, GIS/BIM/STEP data, registries, baseline | [`teknokomo/oksm-omsk`](https://github.com/teknokomo/oksm-omsk) → `omsk-meta-core/` |

Rule: **no territory-specific content enters the universal core** — only profiles contain it. One metaproject = one profile + one or more implementations; the standard is versioned independently with SemVer.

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
- Full method descriptor: **Federated Model-Based Engineering of Metaprojects and Territories**.
- Historical working name: Metaproject Engineering Standard (MPS); renamed and moved to the standalone repository by [`decisions/ADR-0004-oksm-name-and-standalone-repo.md`](decisions/ADR-0004-oksm-name-and-standalone-repo.md).
- Separation of territory-specific work into `oksm-omsk` is recorded in [`decisions/ADR-0005-territory-repositories.md`](decisions/ADR-0005-territory-repositories.md).
- Russian README: [`README.ru.md`](README.ru.md).

## Basis

The 26–27 December 2026 deep research (Gemini Deep Research + ChatGPT Deep Research), its comparison and sources are maintained in the Omsk repository: [`oksm-omsk/research/2026-12-27-metropolis-documentation-methodology/`](https://github.com/teknokomo/oksm-omsk/tree/main/research/2026-12-27-metropolis-documentation-methodology) (`gemini-report.md`, `chatgpt-report.md`, `synthesis.md`, `*-sources.json`).

## Related documents

- OMSK-MEA profile and reference implementation: [`teknokomo/oksm-omsk`](https://github.com/teknokomo/oksm-omsk)
- Profile directory guide: [`profiles/README.md`](profiles/README.md)
- Agent instructions for this repository: [`AGENTS.md`](AGENTS.md)
