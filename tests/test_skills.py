import json
from pathlib import Path
import re
import unittest
import yaml

ROOT = Path(__file__).resolve().parents[1]

class SkillTests(unittest.TestCase):
    def test_frontmatter(self):
        paths = sorted((ROOT / "skills").glob("*/SKILL.md"))
        self.assertGreaterEqual(len(paths), 12)
        for p in paths:
            with self.subTest(skill=p.parent.name):
                _, header, body = p.read_text().split("---", 2)
                meta = yaml.safe_load(header)
                self.assertEqual(meta["name"], p.parent.name)
                self.assertRegex(meta["name"], r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
                self.assertLessEqual(len(meta["name"]), 64)
                self.assertTrue(0 < len(meta["description"]) <= 1024)
                self.assertLessEqual(len(body.splitlines()), 500)
                self.assertEqual(meta["license"], "MIT")
                self.assertNotIn("allowed-tools", meta)

    def test_case_coverage(self):
        cases = json.loads((ROOT / "evals/cases.json").read_text())
        skills = {p.parent.name for p in (ROOT / "skills").glob("*/SKILL.md")}
        self.assertEqual({c["skill"] for c in cases}, skills)
        for case in cases:
            self.assertTrue(case["prompt"])
            self.assertGreaterEqual(len(case["criteria"]), 3)

    def test_upstream_attribution(self):
        data = json.loads((ROOT / "UPSTREAM.json").read_text())
        for entry in data["files"]:
            self.assertTrue((ROOT / entry["destination"]).is_file())
            self.assertRegex(entry["original_sha256"], r"^[a-f0-9]{64}$")
            skill = (ROOT / entry["destination"]).relative_to(ROOT / "skills").parts[0]
            self.assertTrue((ROOT / "skills" / skill / "LICENSE").is_file())
            self.assertIn(data["sources"][entry["repo"]]["revision"], entry["url"])

    def test_skill_reference_paths(self):
        for p in (ROOT / "skills").glob("*/SKILL.md"):
            for ref in re.findall(r"`(references/[^\s`]+\.md)`", p.read_text()):
                self.assertTrue((p.parent / ref).is_file(), str(p) + ": " + ref)

    def test_docs_links(self):
        for filename in ("README.md", "README.zh-CN.md"):
            for target in re.findall(r"\[[^\]]+\]\(([^)]+)\)", (ROOT / filename).read_text()):
                if not target.startswith(("https://", "#")):
                    self.assertTrue((ROOT / target).is_file(), target)

if __name__ == "__main__":
    unittest.main()
