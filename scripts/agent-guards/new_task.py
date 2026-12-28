#!/usr/bin/env python3
"""Scaffolding артефактов агентской задачи OKSM.

Создаёт каталог задачи (по умолчанию `agent-runs/<change-id>/`) с файлами:
  task.yaml, impact.yaml, plan.md, review.yaml — на основе templates/agent/.

Пример:
  python3 scripts/agent-guards/new_task.py --change-id TASK-042 \
    --title "Add residual_tolerance to BalanceSheet" --type schema --risk high
"""
from __future__ import annotations

import argparse
import datetime as dt
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TEMPLATES = ROOT / "templates" / "agent"
DEFAULT_OUT = ROOT / "agent-runs"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--change-id", required=True, help="ID задачи/CR, например TASK-042 или CR-007")
    parser.add_argument("--title", default="", help="Краткое название задачи")
    parser.add_argument("--type", default="docs", choices=["docs", "schema", "template", "validator", "tests", "profile", "research", "other"])
    parser.add_argument("--risk", default="medium", choices=["low", "medium", "high", "critical"])
    parser.add_argument("--out-dir", default="", help="Куда создать каталог задачи (по умолчанию agent-runs/)")
    args = parser.parse_args(argv)

    change_id = args.change_id.strip()
    if not re.fullmatch(r"[A-Za-z][A-Za-z0-9_-]{1,40}", change_id):
        print("ERROR: --change-id должен быть коротким ID [A-Za-z][A-Za-z0-9_-]{1,40}", file=sys.stderr)
        return 1
    base = Path(args.out_dir) if args.out_dir else DEFAULT_OUT
    if not base.is_absolute():
        base = ROOT / base
    out = base / change_id
    out.mkdir(parents=True, exist_ok=True)

    mapping = {
        "TASK-000": change_id,
        "YYYY-MM-DD": dt.date.today().isoformat(),
        "type: docs|schema|template|validator|tests|profile|research|other": f"type: {args.type}",
        'title: ""': f'title: "{args.title.replace(chr(34), chr(39))}"' if args.title else 'title: ""',
        "risk: low|medium|high|critical": f"risk: {args.risk}",
        "risk_guess: low|medium|high|critical": f"risk_guess: {args.risk}",
    }
    for src_name, dst_name in (
        ("task.yaml", "task.yaml"),
        ("impact.yaml", "impact.yaml"),
        ("plan.md", "plan.md"),
        ("review.yaml", "review.yaml"),
    ):
        text = (TEMPLATES / src_name).read_text(encoding="utf-8")
        for old, new in mapping.items():
            text = text.replace(old, new)
        (out / dst_name).write_text(text, encoding="utf-8")
    print(f"created agent task artifacts: {out}")
    for f in ("task.yaml", "impact.yaml", "plan.md", "review.yaml"):
        print(f" - {out / f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
