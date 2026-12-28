#!/usr/bin/env python3
"""L1-гейт агентской разработки OKSM.

Проверяет:
  - компактность и обязательные элементы AGENTS.md;
  - Skills в .agents/skills (Agent Skills frontmatter, имена, описания,
    ссылки, секреты/скрытый Unicode, бюджет описаний);
  - YAML-шаблоны templates/agent/ и eval-файлы .agents/evals/;
  - наличие docs/agent-development.md;
  - запускает validators/validate.py all и unittest-тесты (если не --static-only).

Использование:
  python3 scripts/agent-guards/verify.py
  python3 scripts/agent-guards/verify.py --static-only
  python3 scripts/agent-guards/verify.py --json-out /tmp/l1-report.json
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
HIDDEN_RE = re.compile(r"[\u200b-\u200f\u202a-\u202e\u2060-\u2064\ue000-\uf8ff\ufeff]")
SECRET_PATTERNS = [
    re.compile(r"-----BEGIN (RSA |EC |OPENSSH )?PRIVATE KEY-----"),
    re.compile(r"\bghp_[A-Za-z0-9]{20,}"),
    re.compile(r"\bsk-(proj-)?[A-Za-z0-9_-]{20,}"),
    re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{10,}"),
    re.compile(r"\bvk1\.a\.[A-Za-z0-9_-]{20,}"),
]
REQUIRED_AGENT_FILES = [
    "AGENTS.md",
    "CLAUDE.md",
    "GEMINI.md",
    "docs/agent-development.md",
    "templates/agent/task.yaml",
    "templates/agent/impact.yaml",
    "templates/agent/plan.md",
    "templates/agent/review.yaml",
    "scripts/agent-guards/verify.py",
    "scripts/agent-guards/new_task.py",
    "scripts/claude_skills_bridge.py",
]


def _parse_frontmatter(text: str):
    if not text.startswith("---\n"):
        return None, ""
    end = text.find("\n---\n", 4)
    if end == -1:
        return None, ""
    try:
        data = yaml.safe_load(text[4:end])
    except Exception:
        return None, ""
    if not isinstance(data, dict):
        return None, ""
    return data, text[end + 5 :]


def _strip_code(text: str) -> str:
    out = []
    in_fence = False
    for line in text.splitlines():
        if line.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if not in_fence:
            out.append(line)
    return re.sub(r"`[^`]*`", "", "\n".join(out))


def check_agents(errors: list[str]) -> None:
    agents = ROOT / "AGENTS.md"
    if not agents.is_file():
        errors.append("AGENTS.md отсутствует")
        return
    text = agents.read_text(encoding="utf-8")
    lines = text.splitlines()
    if len(lines) > 150:
        errors.append(f"AGENTS.md длиннее 150 строк ({len(lines)})")
    for needle in (
        "read",
        "analyze",
        "propose",
        "Source of Truth",
        "SoT",
        "scripts/agent-guards/verify.py",
        ".agents/skills/",
        "ADR",
        "human",
        ".agents/skills/",
    ):
        if needle.lower() not in text.lower():
            errors.append(f"AGENTS.md не содержит обязательного ориентира: {needle}")
    if ".opencode/skills" in text:
        errors.append("AGENTS.md содержит устаревшую ссылку .opencode/skills")
    for rel in REQUIRED_AGENT_FILES:
        if not (ROOT / rel).is_file():
            errors.append(f"отсутствует обязательный файл агентской инфраструктуры: {rel}")


def check_skills(errors: list[str]) -> None:
    skills_dir = ROOT / ".agents" / "skills"
    if not skills_dir.is_dir():
        errors.append("нет каталога .agents/skills")
        return
    names: list[str] = []
    total_desc = 0
    for skill_dir in sorted(p for p in skills_dir.iterdir() if p.is_dir() and not p.name.startswith(".")):
        name = skill_dir.name
        names.append(name)
        skill_file = skill_dir / "SKILL.md"
        rel = skill_file.relative_to(ROOT).as_posix()
        if not skill_file.is_file():
            errors.append(f"{rel}: нет SKILL.md")
            continue
        text = skill_file.read_text(encoding="utf-8")
        fm, body = _parse_frontmatter(text)
        if fm is None:
            errors.append(f"{rel}: нет корректного YAML frontmatter")
            continue
        if fm.get("name") != name:
            errors.append(f"{rel}: name={fm.get('name')!r} != папка {name!r}")
        if not NAME_RE.match(name) or len(name) > 64:
            errors.append(f"{rel}: имя должно быть kebab-case до 64 символов")
        desc = fm.get("description")
        if not isinstance(desc, str) or not desc.strip():
            errors.append(f"{rel}: пустое description")
        else:
            total_desc += len(desc)
            if len(desc) > 1024:
                errors.append(f"{rel}: description длиннее 1024 символов")
            if "использ" not in desc.lower() and "use when" not in desc.lower() and "use for" not in desc.lower():
                errors.append(f"{rel}: description должен содержать условие использования")
        if len(text.splitlines()) > 500:
            errors.append(f"{rel}: SKILL.md длиннее 500 строк")
        if "/home/" in text or "../universo-skills" in text or ".opencode/skills" in text:
            errors.append(f"{rel}: локальный/устаревший путь в Skill")
        if HIDDEN_RE.search(text):
            errors.append(f"{rel}: скрытые/private-use Unicode-символы")
        for pat in SECRET_PATTERNS:
            if pat.search(text):
                errors.append(f"{rel}: обнаружен похожий на секрет фрагмент")
                break
        # relative markdown links in SKILL.md
        for m in LINK_RE.finditer(_strip_code(body)):
            target = m.group(1).strip().strip("<>")
            if target.startswith(("http://", "https://", "#", "mailto:")):
                continue
            path_part = target.split("#")[0].strip()
            if not path_part or any(ch in path_part for ch in "{}<>") or " " in path_part:
                continue
            resolved = (skill_dir / path_part).resolve()
            try:
                resolved.relative_to(ROOT.resolve())
            except ValueError:
                errors.append(f"{rel}: ссылка выходит за пределы репозитория: {target}")
                continue
            if not resolved.exists():
                errors.append(f"{rel}: битая относительная ссылка: {target}")
    if len(names) != len(set(names)):
        errors.append("дублирующиеся имена Skills")
    if len(names) < 27:
        errors.append(f"ожидается не менее 27 Skills (P0+P1), найдено {len(names)}")
    if total_desc > 8000:
        errors.append(f"суммарные description Skills {total_desc} > 8000 (ориентир Codex)")


def check_yaml_templates(errors: list[str]) -> None:
    paths = sorted((ROOT / "templates" / "agent").glob("*.yaml")) if (ROOT / "templates" / "agent").is_dir() else []
    paths += sorted((ROOT / ".agents" / "evals").glob("*.yaml")) if (ROOT / ".agents" / "evals").is_dir() else []
    if not paths:
        errors.append("не найдены YAML-шаблоны templates/agent/ и .agents/evals/")
    for path in paths:
        try:
            data = yaml.safe_load(path.read_text(encoding="utf-8"))
            if not isinstance(data, dict):
                errors.append(f"{path.relative_to(ROOT)}: YAML должен быть словарём")
        except Exception as exc:
            errors.append(f"{path.relative_to(ROOT)}: YAML не читается: {exc}")
    evals_file = ROOT / ".agents" / "evals" / "oksm-mvp-evals.yaml"
    if evals_file.is_file():
        try:
            data = yaml.safe_load(evals_file.read_text(encoding="utf-8")) or {}
            skill_names = {p.name for p in (ROOT / ".agents" / "skills").iterdir() if p.is_dir() and not p.name.startswith(".")}
            seen_ids: set[str] = set()
            for item in data.get("evals", []) or []:
                if not isinstance(item, dict):
                    errors.append("evals: элемент должен быть словарём")
                    continue
                eid = str(item.get("id", ""))
                if not eid or eid in seen_ids:
                    errors.append(f"evals: пустой или дублирующийся id {eid!r}")
                seen_ids.add(eid)
                for sk in item.get("expect_skills", []) or []:
                    if sk not in skill_names:
                        errors.append(f"evals/{eid}: неизвестный Skill {sk!r}")
        except Exception as exc:
            errors.append(f"evals: ошибка проверки: {exc}")


def run_command(cmd: list[str], timeout: int = 180) -> tuple[int, str, str]:
    proc = subprocess.run(cmd, cwd=str(ROOT), capture_output=True, text=True, timeout=timeout)
    return proc.returncode, proc.stdout, proc.stderr


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--static-only", action="store_true", help="только статические проверки, без validators/tests")
    parser.add_argument("--json-out", default="", help="путь для сохранения компактного JSON-отчёта")
    args = parser.parse_args(argv)

    errors: list[str] = []
    check_agents(errors)
    check_skills(errors)
    check_yaml_templates(errors)

    commands: list[dict] = []
    if not args.static_only:
        for cmd in (
            [sys.executable, "validators/validate.py", "all"],
            [sys.executable, "-m", "unittest", "discover", "-s", "tests", "-v"],
        ):
            try:
                rc, out, err = run_command(cmd)
            except Exception as exc:
                errors.append(f"команда {' '.join(cmd)} не запустилась: {exc}")
                commands.append({"command": " ".join(cmd), "ok": False, "tail": str(exc)})
                continue
            tail = ((out or "") + "\n" + (err or "")).strip().splitlines()[-12:]
            commands.append({"command": " ".join(cmd), "ok": rc == 0, "tail": "\n".join(tail)})
            if rc != 0:
                errors.append(f"команда не прошла: {' '.join(cmd)} (exit {rc})")

    ok = not errors
    result = {
        "schema_version": 1,
        "ok": ok,
        "static_only": bool(args.static_only),
        "commands": commands,
        "errors": errors,
    }
    if args.json_out:
        out_path = Path(args.json_out)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        for c in commands:
            if not c["ok"]:
                print(f"--- {c['command']} ---", file=sys.stderr)
                print(c["tail"], file=sys.stderr)
        print(f"FAILED: {len(errors)} ошибок L1", file=sys.stderr)
        return 1
    summary = "OK L1: agent guards passed"
    if commands:
        summary += f"; commands: {len(commands)}/{len(commands)} ok"
    print(summary)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
