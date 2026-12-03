"""Structural checks for executable fixture and documented rule agreement."""
from pathlib import Path
import re
import unittest
import yaml

ROOT = Path(__file__).resolve().parents[1] / "skills"

class PrometheusFixtures(unittest.TestCase):
    def test_fixture_matches_documented_expression(self):
        ref = ROOT / "sre-observability-design/references"
        text = (ref / "alert-semantics.md").read_text()
        example = re.search(r"```promql\n(.*?)\n```", text, re.S).group(1)
        rules = yaml.safe_load((ref / "rule-tests/rules.yml").read_text())["groups"][0]["rules"]
        compact = lambda x: re.sub(r"\s+", "", x)
        self.assertEqual(compact(example), compact(rules[0]["expr"]))
        tests = yaml.safe_load((ref / "rule-tests/tests.yml").read_text())["tests"]
        self.assertEqual(len(tests), 4)
        self.assertEqual({r["alert"] for r in rules}, {t["alertname"] for c in tests for t in c["alert_rule_test"]})

    def test_slo_rules_are_scoped_and_paired(self):
        p = ROOT / "sre-slo-engineering/references/burn-rate-examples.md"
        text = p.read_text()
        rules = yaml.safe_load(re.search(r"```yaml\n(.*?)\n```", text, re.S).group(1))["groups"][0]["rules"]
        for r, (long, short, ratio) in zip(rules, [("1h","5m","0.0144"),("6h","30m","0.006"),("3d","6h","0.001")], strict=True):
            expr = r["expr"]
            self.assertEqual(expr.count("sum by (service)"), 4)
            self.assertEqual(expr.count(f"[{long}]"), 2)
            self.assertEqual(expr.count(f"[{short}]"), 2)
            self.assertEqual(expr.count(f"> {ratio}"), 2)
            self.assertIn("and on (service)", expr)
