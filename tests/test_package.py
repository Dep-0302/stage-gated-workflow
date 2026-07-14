from pathlib import Path
import re
import unittest


ROOT = Path(__file__).resolve().parents[1]


class PublicPackageTests(unittest.TestCase):
    def read(self, relative_path: str) -> str:
        return (ROOT / relative_path).read_text(encoding="utf-8")

    def test_required_public_files_exist(self):
        required = {
            "README.md",
            "SKILL.md",
            "LICENSE",
            "CONTRIBUTING.md",
            "SECURITY.md",
            "CHANGELOG.md",
            "docs/VALIDATION.md",
            "templates/gate-record.md",
            "templates/handoff-resume.md",
        }
        missing = sorted(path for path in required if not (ROOT / path).is_file())
        self.assertEqual([], missing)

    def test_skill_frontmatter_and_routes(self):
        skill = self.read("SKILL.md")
        self.assertRegex(skill, r"\A---\nname: stage-gated-workflow\n")
        self.assertIn("description: Use when", skill)
        self.assertIn("## Classify First", skill)
        self.assertIn("## Medium Path", skill)
        self.assertIn("## Large Path", skill)
        self.assertIn("## Failure Triage", skill)
        self.assertIn("## Completion Rule", skill)

    def test_readme_has_four_language_summaries(self):
        readme = self.read("README.md")
        for heading in ("## 中文", "## English", "## Français", "## 日本語"):
            self.assertIn(heading, readme)
        self.assertIn("Small tasks", readme)
        self.assertIn("MIT", readme)

    def test_templates_keep_observable_contract_fields(self):
        gate = self.read("templates/gate-record.md")
        handoff = self.read("templates/handoff-resume.md")
        for field in ("Positive gate", "Negative gate", "Completion evidence", "Failure exit"):
            self.assertIn(field, gate)
        for field in ("Current stage", "Active contract", "First resume step", "Do not do"):
            self.assertIn(field, handoff)

    def test_public_text_has_no_local_or_candidate_only_artifacts(self):
        text = "\n".join(
            path.read_text(encoding="utf-8")
            for path in ROOT.rglob("*")
            if path.is_file()
            and ".git" not in path.parts
            and "tests" not in path.parts
            and path.suffix != ".pyc"
        )
        forbidden = ("未发布到全局 skill", "隔离候选：")
        for phrase in forbidden:
            self.assertNotIn(phrase, text)
        self.assertIsNone(re.search(r"/Users/[A-Za-z0-9._-]+/", text))
        self.assertIsNone(re.search(r"gh[pousr]_[A-Za-z0-9]{20,}", text))
        self.assertNotIn("-----BEGIN PRIVATE KEY-----", text)


if __name__ == "__main__":
    unittest.main()
