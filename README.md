🇬🇧 **English** | 🇷🇺 [Русский](README.ru.md)

[![Version](https://img.shields.io/badge/version-0.1.0-blue)](VERSION)
[![License: Omsk Open License](https://img.shields.io/badge/license-Omsk%20Open%20License-green)](LICENSE.md)

![Teknokomo — 73rd Meridian](docs/assets/teknokomo-om73-en.jpg)

## Developers

Developed by [Vselenskaya Gvardiya (Teknokomo)](https://universo.pro/). Author: Vladimir Levadny.

Made with the support of the [73rd Meridian Consortium](https://om73.ru).

# OKSM — Omsk Kiberplan Standard for Metaprojects

**ОКСМ — Омский киберплановый стандарт метапроектов**

**Federated Model-Based Engineering of Metaprojects and Territories**

Status: **0.1.0 (draft)**.

This is the **territory-agnostic core** for describing and designing large metaprojects and territories as a federated System of Systems. Territory-specific profiles and implementations live in separate repositories; the first profile is **OMSK-MEA** in [`teknokomo/oksm-omsk`](https://github.com/teknokomo/oksm-omsk) (`profiles/omsk/`, with the reference implementation `omsk-meta-core/`).

> Design principle: there is no single ready-made methodology for an entire metropolis. The professional approach is a federated composition of open domain standards with a thin semantic core (canonical IDs + LinkML ontology + graph as a read-model + lifecycle processes). OKSM does not replace ISO/GOST/SysML/IFC/ArchiMate; it defines how to apply them consistently.

## Repository structure

```text
oksm/
├── README.md, README.ru.md, AGENTS.md, CLAUDE.md, LICENSE.md, LICENSE-RU.md, VERSION, CHANGELOG.md
├── docs/                    # normative sections of the universal core (L0–L6, SoT, IDs, governance, conformance, risks)
├── schemas/linkml/oksm_core.yaml
├── templates/               # document and registry templates
├── profiles/README.md       # where territory profiles live (first: OMSK-MEA in oksm-omsk)
├── validators/validate.py   # standard/profile/implementation checks
├── examples/                # example notations and ID/provenance fragments
├── experimental/            # informative Experimental Extension Patterns (not part of conformance)
├── tests/                   # standard tests
└── decisions/               # ADRs (separation, ID policy, versioning, OKSM name, territory repositories, experimental patterns)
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

## Experimental extension patterns

The [`experimental/`](experimental/README.md) directory contains **Experimental Extension Patterns (EEP)** — informative, non-normative architectural patterns that have not yet passed formalization and a pilot. They are **not part of OKSM conformance** and do not change `docs/00–09`, `schemas/linkml/oksm_core.yaml` or `validate.py standard`; see [`decisions/ADR-0006-experimental-extension-patterns.md`](decisions/ADR-0006-experimental-extension-patterns.md).

- [EEP-001 — Interpretation and Evidence Overlay (IEO) / Слой трактовок и доказательств](experimental/eep-001-interpretation-evidence-overlay/README.md) — experimental pattern for a non-authoritative interpretation/evidence layer over SoT (a technical basis for a «трактовочная сеть»).

## Related documents

- OMSK-MEA profile and reference implementation: [`teknokomo/oksm-omsk`](https://github.com/teknokomo/oksm-omsk)
- Profile directory guide: [`profiles/README.md`](profiles/README.md)
- Experimental extension patterns (informative): [`experimental/README.md`](experimental/README.md)
- Agent instructions: [`AGENTS.md`](AGENTS.md) / [`CLAUDE.md`](CLAUDE.md)
- License: [`LICENSE.md`](LICENSE.md) (English) / [`LICENSE-RU.md`](LICENSE-RU.md) (Russian)
