"""Тесты универсального стандарта OKSM / ОКСМ (v0.1.0-draft)."""

from __future__ import annotations

import json
import re
import subprocess
import sys
import unittest
from pathlib import Path

import yaml

STANDARD_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(STANDARD_ROOT / "validators"))

import validate  # noqa: E402


class StandardTests(unittest.TestCase):
    def test_standard_validates(self):
        self.assertEqual(validate.validate_standard(errors=[]), [])

    def test_version_and_changelog(self):
        version = (STANDARD_ROOT / "VERSION").read_text(encoding="utf-8").strip()
        self.assertRegex(version, r"^\d+\.\d+\.\d+$")
        changelog = (STANDARD_ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
        self.assertIn(version, changelog)

    def test_docs_present_and_generic(self):
        docs = sorted((STANDARD_ROOT / "docs").glob("*.md"))
        self.assertGreaterEqual(len(docs), 13)
        joined = "\n".join(p.read_text(encoding="utf-8") for p in docs)
        for needle in (
            "L0", "L6", "Source of truth", "canonical_id", "ISO/IEC 81346", "Conformance",
            "provenance", "WBS", "Stage Gate", "BalanceSheet", "затраты–выпуск", "planned",
        ):
            self.assertIn(needle, joined, needle)
        for forbidden in validate.CORE_FORBIDDEN_TOKENS:
            self.assertNotIn(forbidden, joined)
        self.assertIn("provenance_status: source", joined)
        self.assertNotIn("profiles/omsk", joined)

    def test_schema_yaml(self):
        schema = yaml.safe_load((STANDARD_ROOT / "schemas" / "linkml" / "oksm_core.yaml").read_text(encoding="utf-8"))
        self.assertIn("OKSM", schema.get("title", ""))
        self.assertIn("classes", schema)
        self.assertIn("Entity", schema["classes"])
        for cls in (
            "Portfolio", "Project", "WorkPackage", "Task", "StageGate", "Dependency",
            "Deliverable", "Risk", "RoleAssignment", "Kpi", "Observation", "BudgetLine",
            "VerificationEvidence", "BalanceSheet", "BalanceLine", "ResourceNode",
            "NormativeCoeff", "ScenarioSet", "BalanceModel", "PlanTarget",
        ):
            self.assertIn(cls, schema["classes"], cls)
        for slot in ("canonical_id", "parent", "depends_on", "responsibility", "balance_type", "value_kind", "unit"):
            self.assertIn(slot, schema["slots"], slot)
        self.assertIn("ProvenanceStatus", schema["enums"])
        for enum_name in ("DependencyType", "GateDecision", "RaciRole", "BalanceType", "UnitRegime", "ValueKind"):
            self.assertIn(enum_name, schema["enums"], enum_name)
        self.assertEqual(
            set(schema["enums"]["ProvenanceStatus"]["permissible_values"]),
            {"source", "standard_ref", "catalog_ref", "assumption", "calculation", "simulation", "test", "estimate_tbd"},
        )

    def test_templates_and_examples_yaml(self):
        for path in sorted((STANDARD_ROOT / "templates").glob("*.yaml")) + sorted((STANDARD_ROOT / "examples").glob("*.yaml")):
            with self.subTest(path=path.name):
                self.assertIsInstance(yaml.safe_load(path.read_text(encoding="utf-8")), dict)

    def test_adrs_exist(self):
        adrs = sorted((STANDARD_ROOT / "decisions").glob("ADR-*.md"))
        self.assertGreaterEqual(len(adrs), 3)
        for p in adrs:
            text = p.read_text(encoding="utf-8")
            self.assertIn("## Контекст", text)
            self.assertIn("## Решение", text)


    def test_validator_cli_all(self):
        proc = subprocess.run(
            [sys.executable, str(STANDARD_ROOT / "validators" / "validate.py"), "all"],
            capture_output=True,
            text=True,
            cwd=str(STANDARD_ROOT),
        )
        self.assertEqual(proc.returncode, 0, proc.stderr + proc.stdout)
        self.assertIn("OK all", proc.stdout)

    def test_profile_does_not_leak_into_core(self):
        core_texts = "\n".join(p.read_text(encoding="utf-8") for p in (STANDARD_ROOT / "docs").glob("*.md"))
        for token in validate.CORE_FORBIDDEN_TOKENS:
            self.assertNotIn(token, core_texts)

    def test_research_folder_public_safe(self):
        research = STANDARD_ROOT / "research"
        self.assertTrue((research / "README.md").is_file())
        subdirs = [p for p in research.iterdir() if p.is_dir() and not p.name.startswith(".")]
        self.assertGreaterEqual(len(subdirs), 2)
        for sub in subdirs:
            self.assertTrue((sub / "README.md").is_file(), sub)
        texts = []
        for path in sorted(research.rglob("*")):
            if path.is_file():
                texts.append(path.read_text(encoding="utf-8"))
        joined = "\n".join(texts)
        lowered = joined.lower()
        for token in (
            "/home/", "@gmail", "chat_id", "chat_url", "universo-research", "universo-medio",
            "gitverse.ru", "gemini", "chatgpt", "upstream-universo",
        ):
            self.assertNotIn(token, lowered, token)
        self.assertIsNone(re.search(r"[\ue000-\uf8ff\u200b-\u200f\u202a-\u202e\u2060-\u2064\ufeff]", joined))

    def test_bilingual_readmes_and_identity(self):
        en = (STANDARD_ROOT / "README.md").read_text(encoding="utf-8")
        ru = (STANDARD_ROOT / "README.ru.md").read_text(encoding="utf-8")
        self.assertIn("Omsk Kiberplan Standard for Metaprojects", en)
        self.assertIn("OKSM", en)
        self.assertIn("Омский киберплановый стандарт метапроектов", ru)
        self.assertIn("ОКСМ", ru)
        self.assertTrue((STANDARD_ROOT / "decisions" / "ADR-0004-oksm-name-and-standalone-repo.md").is_file())
        self.assertTrue((STANDARD_ROOT / "decisions" / "ADR-0005-territory-repositories.md").is_file())
        self.assertIn("oksm-omsk", en)
        self.assertIn("oksm-omsk", ru)
        self.assertTrue((STANDARD_ROOT / "profiles" / "README.md").is_file())
        for needle in (
            "Universal Guard", "From one idea", "planetary agglomeration", "Mars base",
            "OKSM-EXEC", "OKSM-BALANCE", "docs/11-portfolio-programme-project-management.md",
            "docs/12-economic-balances.md", "version-0.1.0",
        ):
            self.assertIn(needle, en, needle)
        self.assertNotIn("Vselenskaya Gvardiya", en)
        for needle in (
            "Вселенская Гвардия", "От одной идеи", "планетарную агломерацию", "базу на Марсе",
            "OKSM-EXEC", "OKSM-BALANCE", "docs/11-portfolio-programme-project-management.md",
            "docs/12-economic-balances.md", "version-0.1.0",
        ):
            self.assertIn(needle, ru, needle)
        self.assertNotIn("Важно!", en)
        self.assertNotIn("Важно!", ru)


if __name__ == "__main__":
    unittest.main()
