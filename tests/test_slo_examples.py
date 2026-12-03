"""Run the actual documentation examples, not a duplicated implementation."""
from pathlib import Path
import ast
import contextlib
import io
import re
import unittest
from datetime import timedelta

ROOT = Path(__file__).resolve().parents[1] / "skills/sre-slo-engineering/references"

def definitions(file, name):
    for block in re.findall(r"```python\n(.*?)\n```", (ROOT / file).read_text(), re.S):
        tree = ast.parse(block)
        if any(isinstance(n, (ast.ClassDef, ast.FunctionDef)) and n.name == name for n in tree.body):
            # These are checked-in deterministic documentation snippets, not arbitrary external input.
            namespace = {}
            with contextlib.redirect_stdout(io.StringIO()):
                exec(compile(tree, file, "exec"), namespace)
            return namespace
    raise AssertionError(f"No example defines {name}")

class SloExamples(unittest.TestCase):
    def test_no_requests_not_available(self):
        f = definitions("slo-sli-management.md", "calculate_availability_sli")["calculate_availability_sli"]
        self.assertIsNone(f({"http_2xx": 0, "http_4xx": 0, "total_requests": 0}))
        self.assertAlmostEqual(f({"http_2xx": 98, "http_4xx": 1, "total_requests": 100}), .99)

    def test_cumulative_histogram(self):
        f = definitions("slo-sli-management.md", "calculate_latency_sli")["calculate_latency_sli"]
        self.assertEqual(f({100: 40, 500: 90, float("inf"): 100}), .9)
        self.assertIsNone(f({500: 0, float("inf"): 0}))
        with self.assertRaises(ValueError):
            f({100: 5, float("inf"): 10})

    def test_burn_rate_windows_distinct(self):
        d = definitions("error-budget-policy.md", "check_burn_rate_alerts")
        self.assertEqual([x.burn_rate_threshold for x in d["BURN_RATE_ALERTS"]], [14.4, 6, 1])
        results = d["check_burn_rate_alerts"](.999, {timedelta(hours=1): .98, timedelta(hours=6): .9999})
        self.assertEqual([r.window for r in results], [timedelta(hours=1)])
        self.assertEqual(d["check_burn_rate_alerts"](.999, {}), [])

    def test_budget_undefined_and_invalid_counts(self):
        cls = definitions("error-budget-policy.md", "ErrorBudgetCalculator")["ErrorBudgetCalculator"]
        c = cls(.999)
        self.assertIsNone(c.calculate_budget_status(0, 0)["sli"])
        self.assertIsNone(c.calculate_budget_status(0, 0)["compliant"])
        self.assertAlmostEqual(c.calculate_budget_status(999500, 1000000)["budget_remaining_pct"], 50)
        with self.assertRaises(ValueError):
            c.calculate_budget_status(11, 10)
