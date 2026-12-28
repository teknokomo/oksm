"""Тесты агентской инфраструктуры OKSM и статического L1-гейта."""

from __future__ import annotations

import subprocess
import sys
import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]


class AgentGuardsTests(unittest.TestCase):
    def test_static_l1_guard_passes(self):
        proc = subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "agent-guards" / "verify.py"), "--static-only"],
            capture_output=True, text=True, cwd=str(ROOT),
        )
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        self.assertIn("OK L1", proc.stdout)

    def test_agents_contract_is_compact_and_complete(self):
        text = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
        self.assertLessEqual(len(text.splitlines()), 150)
        for needle in (
            "read", "analyze", "propose", "Source of Truth", "SoT",
            "scripts/agent-guards/verify.py", ".agents/skills/", "ADR", "human",
        ):
            self.assertIn(needle, text, needle)
        for rel in ("CLAUDE.md", "GEMINI.md", "docs/agent-development.md", ".agents/README.md"):
            self.assertTrue((ROOT / rel).is_file(), rel)

    def test_skills_roles_templates_and_evals_exist(self):
        skill_dirs = sorted(p for p in (ROOT / ".agents" / "skills").iterdir() if p.is_dir())
        self.assertGreaterEqual(len(skill_dirs), 27)
        total_desc = 0
        for d in skill_dirs:
            skill = d / "SKILL.md"
            self.assertTrue(skill.is_file(), skill)
            text = skill.read_text(encoding="utf-8")
            self.assertTrue(text.startswith("---\n"), d.name)
            end = text.find("\n---\n", 4)
            fm = yaml.safe_load(text[4:end])
            self.assertEqual(fm["name"], d.name)
            self.assertIn("description", fm)
            total_desc += len(fm["description"])
        self.assertLessEqual(total_desc, 8000)
        for role in ("architect", "implementer", "reviewer", "domain-specialist", "security-reviewer"):
            self.assertTrue((ROOT / ".agents" / "roles" / f"{role}.md").is_file(), role)
        for rel in (
            "templates/agent/task.yaml", "templates/agent/impact.yaml",
            "templates/agent/plan.md", "templates/agent/review.yaml",
        ):
            self.assertTrue((ROOT / rel).is_file(), rel)
        evals = yaml.safe_load((ROOT / ".agents" / "evals" / "oksm-mvp-evals.yaml").read_text(encoding="utf-8"))
        self.assertGreaterEqual(len(evals.get("evals", [])), 8)

    def test_agent_scripts_help(self):
        for script in ("scripts/claude_skills_bridge.py", "scripts/agent-guards/new_task.py"):
            proc = subprocess.run(
                [sys.executable, str(ROOT / script), "--help"],
                capture_output=True, text=True, cwd=str(ROOT),
            )
            self.assertEqual(proc.returncode, 0, script + "\n" + proc.stdout + proc.stderr)


if __name__ == "__main__":
    unittest.main()
