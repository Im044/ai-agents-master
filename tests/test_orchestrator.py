import unittest
from src.orchestrator import run_pipeline


class TestOrchestrator(unittest.TestCase):
    def test_runs_three_stage_pipeline(self) -> None:
        steps = run_pipeline("Deploy monitoring")
        self.assertEqual([s.role for s in steps], ["Researcher", "Builder", "Reviewer"])

    def test_rejects_empty_goal(self) -> None:
        with self.assertRaises(ValueError):
            run_pipeline("   ")


if __name__ == "__main__":
    unittest.main()
