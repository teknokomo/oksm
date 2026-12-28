#!/usr/bin/env python3
"""Локальный адаптер Claude Code: `.agents/skills/` → `.claude/skills/`.

В OKSM канонические Skills лежат в `.agents/skills/` (Agent Skills).
Claude Code читает `.claude/skills/`; скрипт создаёт/пересоздаёт адаптер
локально (каталог в `.gitignore`): symlink на каждый Skill на Unix (копии на
Windows) или копии при `--copy`.

Запуск:
  python3 scripts/claude_skills_bridge.py
  python3 scripts/claude_skills_bridge.py --copy
"""
from __future__ import annotations

import argparse
import os
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / ".agents" / "skills"
BRIDGE = ROOT / ".claude" / "skills"


def build_bridge(mode: str) -> int:
    if not SOURCE.is_dir():
        print(f"ERROR: нет каталога {SOURCE.relative_to(ROOT)}", file=sys.stderr)
        return 1
    if BRIDGE.exists() or BRIDGE.is_symlink():
        if BRIDGE.is_symlink() or BRIDGE.is_file():
            BRIDGE.unlink()
        else:
            shutil.rmtree(BRIDGE)
    BRIDGE.mkdir(parents=True)
    count = 0
    for skill_dir in sorted(p for p in SOURCE.iterdir() if p.is_dir() and not p.name.startswith(".")):
        if not (skill_dir / "SKILL.md").is_file():
            continue
        target = BRIDGE / skill_dir.name
        if mode == "symlink":
            os.symlink(os.path.relpath(skill_dir, BRIDGE), target)
        else:
            shutil.copytree(skill_dir, target)
        count += 1
    print(f"claude skills bridge: {count} skills ({mode}) -> {BRIDGE.relative_to(ROOT)}")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--copy", action="store_true", help="копировать Skills вместо symlink")
    args = parser.parse_args(argv)
    mode = "copy" if args.copy else "symlink"
    if mode == "symlink" and os.name == "nt":
        mode = "copy"
    return build_bridge(mode)


if __name__ == "__main__":
    raise SystemExit(main())
