"""Тесты универсального стандарта OKSM / ОКСМ (v0.1.0)."""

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
        self.assertGreaterEqual(len(docs), 10)
        joined = "\n".join(p.read_text(encoding="utf-8") for p in docs)
        for needle in ("L0", "L6", "Source of truth", "canonical_id", "ISO/IEC 81346", "Conformance", "provenance"):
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
        self.assertIn("canonical_id", schema["slots"])
        self.assertIn("ProvenanceStatus", schema["enums"])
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

    def test_profile_omsk_validates(self):
        profile_dir = STANDARD_ROOT / "profiles" / "omsk"
        self.assertEqual(validate.validate_profile(profile_dir, []), [])
        profile = yaml.safe_load((profile_dir / "profile.yaml").read_text(encoding="utf-8"))
        self.assertEqual(profile["profile_id"], "omsk-mea")
        self.assertEqual(profile["expected_directions_count"], 20)
        self.assertTrue((profile_dir / "compliance-ru.md").is_file())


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

    def test_bilingual_readmes_and_identity(self):
        en = (STANDARD_ROOT / "README.md").read_text(encoding="utf-8")
        ru = (STANDARD_ROOT / "README.ru.md").read_text(encoding="utf-8")
        self.assertIn("Omsk Kiberplan Standard for Metaprojects", en)
        self.assertIn("OKSM", en)
        self.assertIn("Омский киберплановый стандарт метапроектов", ru)
        self.assertIn("ОКСМ", ru)
        self.assertTrue((STANDARD_ROOT / "decisions" / "ADR-0004-oksm-name-and-standalone-repo.md").is_file())
        self.assertTrue((STANDARD_ROOT / "research" / "2026-12-27-metropolis-documentation-methodology" / "synthesis.md").is_file())


if __name__ == "__main__":
    unittest.main()
