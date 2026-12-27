# OKSM — Omsk Kiberplan Standard for Metaprojects

**ОКСМ — Омский киберплановый стандарт метапроектов**

**Federated Model-Based Engineering of Metaprojects and Territories**

Status: **0.1.0 (draft)** — working version of the universal core, extracted on 2026-12-27 from the Omsk Kiberplan methodology research and moved into the standalone repository [`teknokomo/oksm`](https://github.com/teknokomo/oksm).

This is the **territory-agnostic core** for describing and designing large metaprojects and territories as a federated System of Systems. The first profile is **OMSK-MEA** ([`profiles/omsk/`](profiles/omsk/README.md)); the reference implementation is maintained in the Universe Medio workspace (`omsk-meta-core/`).

> Core finding of the 26–27 December 2026 research: there is no single ready-made methodology for an entire metropolis. The professional approach is a federated composition of open domain standards with a thin semantic core (canonical IDs + LinkML ontology + graph as a read-model + lifecycle processes). OKSM does not replace ISO/GOST/SysML/IFC/ArchiMate; it defines how to apply them consistently.

## Repository structure

```text
oksm/
├── README.md, README.ru.md, AGENTS.md, VERSION, CHANGELOG.md
├── docs/                    # normative sections of the universal core (L0–L6, SoT, IDs, governance, conformance, risks)
├── schemas/linkml/oksm_core.yaml
├── templates/               # document and registry templates
├── profiles/omsk/           # OMSK-MEA profile (Omsk, Russian regulatory layer, pilots, Kiberplan)
├── validators/validate.py   # standard/profile/implementation checks
├── examples/                # example notations and ID/provenance fragments
├── tests/                   # standard tests
├── decisions/               # ADRs (standard/profile/implementation separation, ID policy, versioning, OKSM name)
└── research/                # Gemini/ChatGPT deep research and synthesis that founded the standard
```

## Standard, profile, implementation

| Level | Content | Location |
| --- | --- | --- |
| **Standard core** | Levels L0–L6, source of truth, ID policy, documentation baseline, stack/formats, governance/AI, conformance, risks, templates, schemas | this repository, `docs/` + `schemas/` + `templates/` |
| **Profile** | Territory/country/industry specifics: regulations, classifiers, domains, implementation links | `profiles/<name>/` (first: [`profiles/omsk/`](profiles/omsk/README.md)) |
| **Metaproject implementation** | Real directions, programmes, owners, requirements, GIS/BIM/STEP data, registries, baseline | separate repository/folder (reference implementation: `../universo-medio/omsk-meta-core/`) |

Rule: **no territory-specific content enters the universal core** — only profiles contain it. One metaproject = one profile + one or more implementations; the standard is versioned independently with SemVer.

## Quick start

```bash
# validate the standard itself
python3 validators/validate.py standard

# validate the OMSK-MEA profile
python3 validators/validate.py profile profiles/omsk

# validate the standard and all profiles
python3 validators/validate.py all

# run the standard test suite
python3 -m unittest discover -s tests -v

# validate an external implementation (when universo-medio is checked out next to oksm)
python3 validators/validate.py project ../universo-medio/omsk-meta-core --profile profiles/omsk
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
- Russian README: [`README.ru.md`](README.ru.md).

## Basis

The 26–27 December 2026 deep research (Gemini Deep Research + ChatGPT Deep Research), its comparison and sources are stored in [`research/2026-12-27-metropolis-documentation-methodology/`](research/2026-12-27-metropolis-documentation-methodology/README.md) (`gemini-report.md`, `chatgpt-report.md`, `synthesis.md`, `*-sources.json`).

## Related documents

- OMSK-MEA profile: [`profiles/omsk/README.md`](profiles/omsk/README.md)
- Reference implementation (Universe Medio workspace): `../universo-medio/omsk-meta-core/README.md`
- Megamachine engineering profile (L4–L5, Universe Medio workspace): `../universo-medio/docs/megamachine-engineering.md`
- Agent instructions for this repository: [`AGENTS.md`](AGENTS.md)
