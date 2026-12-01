import json
from pathlib import Path
import re
import unittest
import yaml

ROOT = Path(__file__).resolve().parents[1]

class SkillTests(unittest.TestCase):
    def test_frontmatter(self):
        paths = sorted((ROOT / "skills").glob("*/SKILL.md"))
        self.assertEqual(len(paths), 8)
        for p in paths:
            with self.subTest(skill=p.parent.name):
                _, header, body = p.read_text().split("---", 2)
                meta = yaml.safe_load(header)
                self.assertEqual(meta["name"], p.parent.name)
                self.assertRegex(meta["name"], r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
                self.assertLessEqual(len(meta["name"]), 64)
                self.assertTrue(0 < len(meta["description"]) <= 1024)
                self.assertLessEqual(len(body.splitlines()), 100)
                self.assertEqual(meta["license"], "MIT")
                self.assertNotIn("allowed-tools", meta)

    def test_case_coverage(self):
        cases = json.loads((ROOT / "evals/cases.json").read_text())
        skills = {p.parent.name for p in (ROOT / "skills").glob("*/SKILL.md")}
        self.assertEqual({c["skill"] for c in cases}, skills)
        for case in cases:
            self.assertTrue(case["prompt"])
            self.assertGreaterEqual(len(case["criteria"]), 3)

    def test_docs_links(self):
        for filename in ("README.md", "README.zh-CN.md"):
            for target in re.findall(r"\[[^\]]+\]\(([^)]+)\)", (ROOT / filename).read_text()):
                if not target.startswith(("https://", "#")):
                    self.assertTrue((ROOT / target).is_file(), target)

if __name__ == "__main__":
    unittest.main()
