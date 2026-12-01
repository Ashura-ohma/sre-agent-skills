"""Executable regressions for copied database examples and pure CI graph fixtures."""
from pathlib import Path
from collections import Counter
import re
import sqlite3
import unittest
import yaml

ROOT = Path(__file__).resolve().parents[1]
DB = ROOT / "skills/sre-database-performance/references/query-optimization.md"
CI = ROOT / "skills/sre-devops-pipelines/references/pipeline-example.yml"

def snippet_pair(heading):
    text = DB.read_text()
    section = text.split(f"### {heading}\n",1)[1]
    sql = re.search(r"```sql\n(.*?)\n```", section,re.S).group(1)
    sql = re.sub(r"^--.*$", "", sql, flags=re.M)
    return [statement.strip() for statement in sql.split(";") if statement.strip()]

class ExpansionRegression(unittest.TestCase):
    def setUp(self):
        self.db=sqlite3.connect(":memory:")
        self.db.executescript("""
        CREATE TABLE users (id INTEGER PRIMARY KEY, email TEXT);
        CREATE TABLE orders (id INTEGER PRIMARY KEY, user_id INTEGER, status TEXT, total REAL);
        INSERT INTO users VALUES (1,'duplicate@example.invalid'),(2,'duplicate@example.invalid'),
          (3,NULL),(4,NULL),(5,'none@example.invalid'),(6,'different@example.invalid');
        INSERT INTO orders VALUES (1,1,'completed',100),(2,1,'completed',200),(3,2,'completed',150),
          (4,3,'completed',NULL),(5,4,'completed',120),(6,5,'pending',90),(7,6,'completed',2000),
          (8,NULL,'completed',4000),(9,1,'completed',1500);
        """)
    def tearDown(self): self.db.close()

    def compare_pair(self,heading):
        before,after=snippet_pair(heading)
        a=Counter(self.db.execute(before).fetchall())
        b=Counter(self.db.execute(after).fetchall())
        self.assertEqual(a,b)
        return a

    def test_distinct_rewrite_preserves_duplicate_and_null_values(self):
        a=self.compare_pair("Optimize DISTINCT")
        self.assertEqual(a[("duplicate@example.invalid",)],1)
        self.assertEqual(a[(None,)],1)

    def test_correlated_aggregate_rewrite(self):
        self.assertGreater(len(self.compare_pair("Eliminate Subqueries")),0)

    def test_positive_in_exists_rewrite(self):
        self.assertGreater(len(self.compare_pair("Use EXISTS Instead of IN")),0)

    def test_pipeline_dag_required_gates(self):
        doc=yaml.safe_load(CI.read_text())
        self.assertEqual(set(doc["build"]["needs"]),{"lint","unit"})
        self.assertEqual(doc["unit"]["needs"],[])
        # A required lint failure or unit failure cannot satisfy the declared build prerequisites.
        for succeeded,expected in [({"lint","unit"},True),({"unit"},False),({"lint"},False),(set(),False)]:
            self.assertEqual(set(doc["build"]["needs"]) <= succeeded,expected)

    def test_routing_fixture_names(self):
        import json
        names={p.parent.name for p in (ROOT / "skills").glob("*/SKILL.md")}
        cases=json.loads((ROOT/"evals/routing-cases.json").read_text())
        for c in cases:
            self.assertTrue(set(c["expected_primary"]+c["acceptable_secondary"]) <= names)
        self.assertTrue(any(not c["expected_primary"] for c in cases))

    def test_docker_build_before_prune(self):
        p=ROOT/"skills/sre-devops-pipelines/references/docker-patterns.md"
        section=p.read_text().split("## Multi-stage Dockerfile (Node.js)",1)[1].split("## Multi-stage Dockerfile (Python)",1)[0]
        self.assertLess(section.index("RUN npm ci"),section.index("RUN npm run build"))
        self.assertLess(section.index("RUN npm run build"),section.index("npm prune --omit=dev"))
        self.assertNotIn("npm ci --only=production",section)
