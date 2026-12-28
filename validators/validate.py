#!/usr/bin/env python3
"""Валидатор стандарта OKSM (ОКСМ), профилей и реализаций.

Использование:
  python3 validators/validate.py standard
  python3 validators/validate.py profile profiles/omsk
  python3 validators/validate.py project ../oksm-omsk/omsk-meta-core --profile profiles/omsk
  python3 validators/validate.py all

Проверки не заменяют LinkML/StrictDoc/SysML/IDS-валидаторы, а контролируют
структуру, обязательные поля, ссылки, версии и отсутствие специфики профиля
в универсальном ядре.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

import yaml

STANDARD_ROOT = Path(__file__).resolve().parents[1]

SEMVER_RE = re.compile(r"^\d+\.\d+\.\d+$")
ID_RE = re.compile(r"^[a-z][a-z0-9_-]*:[a-z][a-z0-9_-]*:[A-Za-z0-9._-]+$")
PROFILE_ID_RE = re.compile(r"^[a-z][a-z0-9_-]*$")

REQUIRED_DOCS = [
    "00-concepts.md",
    "01-levels.md",
    "02-source-of-truth.md",
    "03-identifiers.md",
    "04-documentation-baseline.md",
    "05-stack-and-formats.md",
    "06-governance-and-ai.md",
    "07-conformance.md",
    "08-roadmap-and-pilots.md",
    "09-risks.md",
    "10-megaprojects-from-idea-to-parts.md",
    "11-portfolio-programme-project-management.md",
    "12-economic-balances.md",
]
REQUIRED_TEMPLATES = [
    "README.md",
    "charter.md",
    "adr.md",
    "change-request.md",
    "direction-registry.yaml",
    "programme-register.yaml",
    "source-of-truth-register.yaml",
    "id-policy.md",
    "requirements.sdoc",
    "interface-control-document.md",
    "risk-register.yaml",
    "digital-twin-use-case.md",
    "portfolio-register.yaml",
    "wbs-register.yaml",
    "stage-gate-checklist.md",
    "raci-matrix.yaml",
    "balance-sheet.yaml",
    "scenario-register.yaml",
    "norms-register.yaml",
    "plan-targets.yaml",
]
REQUIRED_EXAMPLES = [
    "README.md",
    "ids-and-aliases.yaml",
    "sysml-v2-sos-fragment.sysml",
    "archimate-programme-fragment.yaml",
    "linkml-instance-example.yaml",
    "management-and-balance-example.yaml",
    "relations-and-traceability.md",
]
CORE_FORBIDDEN_TOKENS = ["Омск", "Омское", "Киберплан", "57193", "КСИ", "СПДС"]
LIFECYCLE = {"draft", "proposed", "approved", "baseline", "obsolete"}
DIRECTION_STATUSES = LIFECYCLE
PROGRAMME_STATUSES = LIFECYCLE | {"planned", "active", "completed", "cancelled"}
STANDARD_STATUSES = {"verify", "referenced", "adopted", "obsolete"}


def _load_yaml(path: Path, errors: list[str]):
    try:
        return yaml.safe_load(path.read_text(encoding="utf-8"))
    except Exception as exc:  # pragma: no cover
        errors.append(f"{path}: YAML не читается: {exc}")
        return None


def _check_required_files(base: Path, names: list[str], errors: list[str]) -> None:
    for name in names:
        path = base / name
        if not path.is_file():
            errors.append(f"отсутствует обязательный файл: {path}")
        elif path.stat().st_size == 0:
            errors.append(f"пустой обязательный файл: {path}")


def _parse_constraint(constraint: str) -> tuple[tuple[int, int, int], tuple[int, int, int]] | None:
    """Поддерживает формат '>=x.y.z <a.b.c' (базовый диапазон профиля)."""
    if not isinstance(constraint, str):
        return None
    m = re.fullmatch(r">=\s*(\d+\.\d+\.\d+)\s+<\s*(\d+\.\d+\.\d+)", constraint.strip())
    if not m:
        return None
    low = tuple(int(x) for x in m.group(1).split("."))
    high = tuple(int(x) for x in m.group(2).split("."))
    return low, high  # type: ignore[return-value]


def validate_standard(root: Path = STANDARD_ROOT, errors: list[str] | None = None) -> list[str]:
    errors = errors if errors is not None else []
    if not root.is_dir():
        errors.append(f"нет каталога стандарта: {root}")
        return errors
    for name in ("README.md", "AGENTS.md", "VERSION", "CHANGELOG.md", "research/README.md"):
        if not (root / name).is_file():
            errors.append(f"отсутствует {root / name}")
    research_dir = root / "research"
    if research_dir.is_dir():
        for sub in sorted(p for p in research_dir.iterdir() if p.is_dir() and not p.name.startswith(".")):
            if not (sub / "README.md").is_file():
                errors.append(f"в research/{sub.name} отсутствует README.md")
    version_file = root / "VERSION"
    version = version_file.read_text(encoding="utf-8").strip() if version_file.is_file() else ""
    if not SEMVER_RE.match(version):
        errors.append(f"VERSION должен быть SemVer (x.y.z), получено: {version!r}")
    changelog = root / "CHANGELOG.md"
    if changelog.is_file() and version and version not in changelog.read_text(encoding="utf-8"):
        errors.append(f"CHANGELOG.md не содержит версию {version}")

    docs_dir = root / "docs"
    _check_required_files(docs_dir, REQUIRED_DOCS, errors)
    for name in REQUIRED_DOCS:
        path = docs_dir / name
        if path.is_file():
            text = path.read_text(encoding="utf-8")
            if not text.lstrip().startswith("# "):
                errors.append(f"{path}: должен начинаться с заголовка '# '")
            for token in CORE_FORBIDDEN_TOKENS:
                if token in text:
                    errors.append(f"{path}: специфика профиля ({token!r}) не должна быть в универсальном ядре")

    schema_path = root / "schemas" / "linkml" / "oksm_core.yaml"
    if not schema_path.is_file():
        errors.append(f"отсутствует схема: {schema_path}")
    else:
        schema = _load_yaml(schema_path, errors)
        if isinstance(schema, dict):
            for key in ("id", "name", "classes", "slots", "enums", "default_prefix"):
                if key not in schema:
                    errors.append(f"{schema_path}: нет ключа {key}")
            classes = schema.get("classes") or {}
            slots = schema.get("slots") or {}
            if "Entity" not in classes:
                errors.append(f"{schema_path}: нет класса Entity")
            for slot_name in ("canonical_id", "kind", "name", "status", "provenance"):
                if slot_name not in slots:
                    errors.append(f"{schema_path}: нет слота {slot_name}")
            for class_name in (
                "Portfolio", "Project", "WorkPackage", "Task", "Milestone", "StageGate",
                "Dependency", "Deliverable", "Risk", "RoleAssignment", "Kpi", "Observation", "BudgetLine",
                "VerificationEvidence", "BalanceSheet", "BalanceLine", "ResourceNode",
                "NormativeCoeff", "ScenarioSet", "BalanceModel", "PlanTarget",
                "ResourceCapacity", "Constraint", "PriceIndex",
            ):
                if class_name not in classes:
                    errors.append(f"{schema_path}: нет класса {class_name}")
                else:
                    for slot_name in classes[class_name].get("slots", []) or []:
                        if slot_name not in slots:
                            errors.append(f"{schema_path}: класс {class_name} ссылается на неизвестный слот {slot_name}")
            for slot_name in (
                "parent", "depends_on", "dependency_type", "gate_decision", "responsibility",
                "balance_type", "unit_regime", "resource_ref", "coefficient_value",
                "scenario_ref", "sot_ref", "unit", "period", "provenance", "value_kind",
            ):
                if slot_name not in slots:
                    errors.append(f"{schema_path}: нет слота {slot_name}")
            enums = schema.get("enums") or {}
            for enum_name in (
                "LifecycleStatus", "ProvenanceStatus", "DependencyType", "GateDecision",
                "RaciRole", "BalanceType", "UnitRegime", "ResourceNodeKind", "ValueKind",
            ):
                if enum_name not in enums:
                    errors.append(f"{schema_path}: нет enum {enum_name}")
            if "ProvenanceStatus" in enums:
                allowed_prov = {"source", "standard_ref", "catalog_ref", "assumption", "calculation", "simulation", "test", "estimate_tbd"}
                actual_prov = set(enums["ProvenanceStatus"].get("permissible_values") or {})
                if actual_prov != allowed_prov:
                    errors.append(f"{schema_path}: ProvenanceStatus должен содержать {sorted(allowed_prov)}")

    templates_dir = root / "templates"
    _check_required_files(templates_dir, REQUIRED_TEMPLATES, errors)
    for path in sorted(templates_dir.glob("*.yaml")):
        data = _load_yaml(path, errors)
        if not isinstance(data, dict):
            errors.append(f"{path}: шаблон YAML должен быть словарём")
    sdoc = templates_dir / "requirements.sdoc"
    if sdoc.is_file() and "[DOCUMENT]" not in sdoc.read_text(encoding="utf-8"):
        errors.append(f"{sdoc}: нет секции [DOCUMENT]")

    examples_dir = root / "examples"
    _check_required_files(examples_dir, REQUIRED_EXAMPLES, errors)
    for path in sorted(examples_dir.glob("*.yaml")):
        _load_yaml(path, errors)

    decisions_dir = root / "decisions"
    adrs = sorted(decisions_dir.glob("ADR-*.md")) if decisions_dir.is_dir() else []
    if len(adrs) < 3:
        errors.append(f"{decisions_dir}: ожидается не менее 3 ADR, найдено {len(adrs)}")

    for required_path in (
        root / "validators" / "validate.py",
        root / "tests" / "test_standard.py",
        root / "profiles" / "README.md",
    ):
        if not required_path.is_file():
            errors.append(f"отсутствует {required_path}")
    return errors


def validate_profile(profile_dir: Path, errors: list[str] | None = None) -> list[str]:
    errors = errors if errors is not None else []
    profile_dir = profile_dir.resolve()
    for name in ("README.md", "profile.yaml"):
        if not (profile_dir / name).is_file():
            errors.append(f"профиль {profile_dir}: отсутствует {name}")
    pfile = profile_dir / "profile.yaml"
    if not pfile.is_file():
        return errors
    data = _load_yaml(pfile, errors)
    if not isinstance(data, dict):
        errors.append(f"{pfile}: профиль должен быть словарём")
        return errors
    required = ("profile_id", "name", "version", "standard", "territory", "language", "status", "implementation")
    for key in required:
        if key not in data or data[key] in (None, ""):
            errors.append(f"{pfile}: нет обязательного поля {key}")
    if "profile_id" in data and not PROFILE_ID_RE.match(str(data["profile_id"])):
        errors.append(f"{pfile}: profile_id должен быть slug [a-z0-9_-]")
    if "version" in data and not SEMVER_RE.match(str(data["version"])):
        errors.append(f"{pfile}: version должен быть SemVer")
    if "standard" in data:
        constraint = _parse_constraint(str(data["standard"]))
        if constraint is None:
            errors.append(f"{pfile}: standard должен быть диапазоном '>=x.y.z <a.b.c'")
        else:
            version_file = STANDARD_ROOT / "VERSION"
            if version_file.is_file():
                cur = tuple(int(x) for x in version_file.read_text(encoding="utf-8").strip().split("."))
                low, high = constraint
                if not (low <= cur < high):  # type: ignore[operator]
                    errors.append(f"{pfile}: профиль несовместим с версией стандарта {cur}")
    standard_root = STANDARD_ROOT.resolve()

    def _check_profile_ref(key: str, *, require_file: bool = False) -> None:
        value = data.get(key)
        if not value:
            return
        raw = str(value)
        if raw.startswith(("http://", "https://")):
            return
        path = (profile_dir / raw).resolve()
        try:
            path.relative_to(standard_root)
        except ValueError:
            # Внешняя ссылка на реализацию/реестры (например, ../oksm-omsk/omsk-meta-core):
            # существование проверяется при validate_project, а не при автономной проверке профиля.
            return
        exists = path.is_file() if require_file else path.exists()
        if not exists:
            errors.append(f"{pfile}: {key} не найден: {path}")

    _check_profile_ref("implementation")
    _check_profile_ref("directions_registry", require_file=True)
    _check_profile_ref("programmes_registry", require_file=True)
    compliance = data.get("compliance")
    if compliance and not (profile_dir / str(compliance)).is_file():
        errors.append(f"{pfile}: compliance-файл не найден: {profile_dir / str(compliance)}")
    if not (profile_dir / "compliance-ru.md").is_file() and profile_dir.name == "omsk":
        errors.append(f"{profile_dir}: нет compliance-ru.md")
    return errors


def validate_project(
    project_dir: Path,
    profile_dir: Path | None = None,
    errors: list[str] | None = None,
) -> list[str]:
    errors = errors if errors is not None else []
    project_dir = project_dir.resolve()
    if not project_dir.is_dir():
        errors.append(f"нет каталога реализации: {project_dir}")
        return errors
    for name in ("README.md", "AGENTS.md", "VERSION"):
        if not (project_dir / name).is_file():
            errors.append(f"реализация: отсутствует {project_dir / name}")
    version_file = project_dir / "VERSION"
    if version_file.is_file():
        pv = version_file.read_text(encoding="utf-8").strip()
        if not SEMVER_RE.match(pv):
            errors.append(f"реализация: VERSION не SemVer: {pv!r}")
    for rel in (
        "requirements/README.md",
        "architecture/README.md",
        "ci/README.md",
        "tools/README.md",
        "generated/README.md",
        "domains/README.md",
        "registry/standards.yaml",
        "registry/organisations.yaml",
        "portfolio/directions.yaml",
        "portfolio/programmes.yaml",
        "ontology/omsk_core.yaml",
    ):
        if not (project_dir / rel).is_file():
            errors.append(f"реализация: отсутствует {rel}")
    decisions_dir = project_dir / "decisions"
    if not decisions_dir.is_dir() or not list(decisions_dir.glob("ADR-*.md")):
        errors.append("реализация: нет ADR в decisions/")

    config_files = sorted((project_dir / "config").glob("*.config.json")) if (project_dir / "config").is_dir() else []
    if not config_files:
        errors.append("реализация: нет config/*.config.json")
    config = None
    for cf in config_files:
        try:
            config = json.loads(cf.read_text(encoding="utf-8"))
        except Exception as exc:
            errors.append(f"{cf}: JSON не читается: {exc}")
    if isinstance(config, dict):
        std_path = config.get("standard")
        if std_path:
            abs_std = (project_dir / str(std_path)).resolve()
            if not abs_std.exists():
                errors.append(f"config: standard не найден: {abs_std}")
        std_ver = config.get("standard_version")
        if std_ver:
            sf = STANDARD_ROOT / "VERSION"
            cur = sf.read_text(encoding="utf-8").strip() if sf.is_file() else ""
            if std_ver != cur:
                errors.append(f"config: standard_version={std_ver!r} != VERSION стандарта {cur!r}")
        if profile_dir is None and config.get("profile_path"):
            profile_dir = (project_dir / str(config["profile_path"])).resolve()
        if profile_dir is not None:
            pfile = profile_dir / "profile.yaml"
            if pfile.is_file():
                pdata = _load_yaml(pfile, errors)
                if isinstance(pdata, dict) and config.get("profile") and config["profile"] != pdata.get("profile_id"):
                    errors.append(f"config: profile={config.get('profile')!r} != profile_id профиля {pdata.get('profile_id')!r}")
                if isinstance(pdata, dict) and config.get("profile_version") and config["profile_version"] != pdata.get("version"):
                    errors.append("config: profile_version не совпадает с версией профиля")

    directions_data = _load_yaml(project_dir / "portfolio" / "directions.yaml", errors)
    direction_ids: set[str] = set()
    if isinstance(directions_data, dict):
        directions = directions_data.get("directions")
        if not isinstance(directions, list) or not directions:
            errors.append("directions.yaml: нет списка directions")
        else:
            for i, item in enumerate(directions):
                if not isinstance(item, dict):
                    errors.append(f"directions[{i}]: должен быть словарём")
                    continue
                for key in ("canonical_id", "code", "name", "owner", "status", "source_ref"):
                    if not item.get(key):
                        errors.append(f"directions[{i}]: нет поля {key}")
                cid = str(item.get("canonical_id", ""))
                if not ID_RE.match(cid) or ":direction:" not in cid:
                    errors.append(f"directions[{i}]: неверный canonical_id {cid!r}")
                if cid in direction_ids:
                    errors.append(f"directions[{i}]: дублирующийся canonical_id {cid}")
                direction_ids.add(cid)
                if item.get("status") not in DIRECTION_STATUSES:
                    errors.append(f"directions[{i}]: недопустимый status {item.get('status')!r}")
            if profile_dir is not None:
                pdata = _load_yaml(profile_dir / "profile.yaml", [])
                if isinstance(pdata, dict) and pdata.get("expected_directions_count") is not None:
                    expected = int(pdata["expected_directions_count"])
                    if len(directions) != expected:
                        errors.append(f"directions.yaml: ожидалось {expected} направлений, найдено {len(directions)}")

    programmes_data = _load_yaml(project_dir / "portfolio" / "programmes.yaml", errors)
    programme_ids: set[str] = set()
    if isinstance(programmes_data, dict):
        programmes = programmes_data.get("programmes")
        if not isinstance(programmes, list) or not programmes:
            errors.append("programmes.yaml: нет списка programmes")
        else:
            for i, item in enumerate(programmes):
                if not isinstance(item, dict):
                    errors.append(f"programmes[{i}]: должен быть словарём")
                    continue
                for key in ("canonical_id", "name", "owner", "status", "source_ref"):
                    if not item.get(key):
                        errors.append(f"programmes[{i}]: нет поля {key}")
                cid = str(item.get("canonical_id", ""))
                if not ID_RE.match(cid) or ":programme:" not in cid:
                    errors.append(f"programmes[{i}]: неверный canonical_id {cid!r}")
                if cid in programme_ids:
                    errors.append(f"programmes[{i}]: дублирующийся canonical_id {cid}")
                programme_ids.add(cid)
                if item.get("status") not in PROGRAMME_STATUSES:
                    errors.append(f"programmes[{i}]: недопустимый status {item.get('status')!r}")
                refs = item.get("directions") or []
                if not isinstance(refs, list) or not refs:
                    errors.append(f"programmes[{i}]: нет ссылок directions")
                else:
                    for ref in refs:
                        if ref not in direction_ids:
                            errors.append(f"programmes[{i}]: ссылка на неизвестное направление {ref!r}")

    standards_data = _load_yaml(project_dir / "registry" / "standards.yaml", errors)
    if isinstance(standards_data, dict):
        entries = standards_data.get("standards")
        if not isinstance(entries, list) or not entries:
            errors.append("standards.yaml: нет списка standards")
        else:
            seen = set()
            for i, item in enumerate(entries):
                if not isinstance(item, dict):
                    errors.append(f"standards[{i}]: должен быть словарём")
                    continue
                for key in ("id", "name", "role", "status"):
                    if not item.get(key):
                        errors.append(f"standards[{i}]: нет поля {key}")
                if item.get("id") in seen:
                    errors.append(f"standards[{i}]: дублирующийся id {item.get('id')!r}")
                seen.add(item.get("id"))
                if item.get("status") not in STANDARD_STATUSES:
                    errors.append(f"standards[{i}]: недопустимый status {item.get('status')!r}")

    orgs_data = _load_yaml(project_dir / "registry" / "organisations.yaml", errors)
    if isinstance(orgs_data, dict) and isinstance(orgs_data.get("organisations"), list):
        seen = set()
        for i, item in enumerate(orgs_data["organisations"]):
            if not isinstance(item, dict):
                errors.append(f"organisations[{i}]: должен быть словарём")
                continue
            cid = str(item.get("canonical_id", ""))
            if not ID_RE.match(cid):
                errors.append(f"organisations[{i}]: неверный canonical_id {cid!r}")
            if cid in seen:
                errors.append(f"organisations[{i}]: дублирующийся canonical_id {cid}")
            seen.add(cid)

    ontology = _load_yaml(project_dir / "ontology" / "omsk_core.yaml", errors)
    if isinstance(ontology, dict):
        for key in ("profile_id", "extends", "namespace"):
            if not ontology.get(key):
                errors.append(f"ontology/omsk_core.yaml: нет поля {key}")

    if profile_dir is not None:
        validate_profile(profile_dir, errors)
    return errors


def _report(errors: list[str], ok_msg: str) -> int:
    if errors:
        for e in errors:
            print("ERROR:", e, file=sys.stderr)
        print(f"FAILED: {len(errors)} ошибок", file=sys.stderr)
        return 1
    print(ok_msg)
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("standard")
    p_profile = sub.add_parser("profile")
    p_profile.add_argument("path", nargs="?", default=str(STANDARD_ROOT / "profiles" / "omsk"))
    p_project = sub.add_parser("project")
    p_project.add_argument("path", help="путь к каталогу реализации (например, ../oksm-omsk/omsk-meta-core)")
    p_project.add_argument("--profile", default=None)
    sub.add_parser("all")
    args = parser.parse_args(argv)

    if args.command == "standard":
        return _report(validate_standard(), f"OK OKSM standard {STANDARD_ROOT} v{(STANDARD_ROOT / 'VERSION').read_text(encoding='utf-8').strip()}")
    if args.command == "profile":
        return _report(validate_profile(Path(args.path)), f"OK profile {Path(args.path).resolve()}")
    if args.command == "project":
        profile = Path(args.profile).resolve() if args.profile else None
        return _report(validate_project(Path(args.path), profile), f"OK project {Path(args.path).resolve()}")
    if args.command == "all":
        errors: list[str] = []
        validate_standard(errors=errors)
        profiles_root = STANDARD_ROOT / "profiles"
        profile_dirs = sorted(p.parent for p in profiles_root.glob("*/profile.yaml"))
        for profile_dir in profile_dirs:
            validate_profile(profile_dir, errors)
        return _report(errors, f"OK all: OKSM standard + profiles ({len(profile_dirs)})")
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
