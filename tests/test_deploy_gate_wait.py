"""deploy-pages must wait for the PR acceptance gate and block on failure."""
import re, sys, unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "scripts"))
import check_gate_before_deploy as g  # noqa: E402

G = g.GATE_NAME


class Decide(unittest.TestCase):
    def test_pass(self):
        self.assertEqual(g.decide([{"id": 1, "name": G, "status": "completed", "conclusion": "success"}])[0], "pass")

    def test_fail_cancelled_and_skipped_block(self):
        for c in ("failure", "cancelled", "timed_out", "skipped"):
            self.assertEqual(g.decide([{"id": 1, "name": G, "status": "completed", "conclusion": c}])[0], "fail", c)

    def test_wait_when_missing_or_running(self):
        self.assertEqual(g.decide([])[0], "wait")
        self.assertEqual(g.decide([{"id": 1, "name": "other", "status": "completed", "conclusion": "success"}])[0], "wait")
        self.assertEqual(g.decide([{"id": 1, "name": G, "status": "in_progress", "conclusion": None}])[0], "wait")

    def test_latest_rerun_wins(self):
        runs = [{"id": 1, "name": G, "status": "completed", "conclusion": "failure"},
                {"id": 2, "name": G, "status": "completed", "conclusion": "success"}]
        self.assertEqual(g.decide(runs)[0], "pass")
        runs[1]["conclusion"] = "failure"; runs[0]["conclusion"] = "success"
        self.assertEqual(g.decide(runs)[0], "fail")


class PickPr(unittest.TestCase):
    def test_merged_main_only_newest(self):
        prs = [{"number": 1, "merged_at": None, "base": {"ref": "main"}},
               {"number": 2, "merged_at": "2026-01-01T00:00:00Z", "base": {"ref": "dev"}},
               {"number": 3, "merged_at": "2026-01-02T00:00:00Z", "base": {"ref": "main"}},
               {"number": 4, "merged_at": "2026-01-03T00:00:00Z", "base": {"ref": "main"}}]
        self.assertEqual(g.pick_pr(prs)["number"], 4)
        self.assertIsNone(g.pick_pr(prs[:2]))


class Workflow(unittest.TestCase):
    def setUp(self):
        self.w = (REPO / ".github/workflows/deploy-pages.yml").read_text()

    def test_gate_step_runs_before_staging_and_deploy(self):
        i = self.w.index("check_gate_before_deploy.py")
        self.assertLess(i, self.w.index("Stage dashboard files"))
        self.assertLess(i, self.w.index("Deploy to gh-pages"))
        self.assertLess(i, self.w.index("ci_validate_datajs.py"))

    def test_permissions_and_timeout(self):
        self.assertIn("checks: read", self.w)
        self.assertIn("pull-requests: read", self.w)
        self.assertGreaterEqual(int(re.search(r"timeout-minutes:\s*(\d+)", self.w).group(1)), 20)

    def test_gate_name_matches_gate_workflow(self):
        gate = (REPO / ".github/workflows/production-acceptance-gate.yml").read_text()
        self.assertIn(f'name: "{G}"', gate)

    def test_actions_still_pinned(self):
        for ref in re.findall(r"uses:\s*\S+@(\S+)", self.w):
            self.assertRegex(ref, r"^[0-9a-f]{40}$")


if __name__ == "__main__":
    unittest.main()
