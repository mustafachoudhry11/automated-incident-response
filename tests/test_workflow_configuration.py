"""Sanity checks for the lab's workflow configuration."""
import unittest
from pathlib import Path


class WorkflowConfigurationTests(unittest.TestCase):
    def test_workflow_uses_full_history_checkout(self):
        workflow = Path(".github/workflows/tests.yml").read_text(encoding="utf-8")
        self.assertIn("fetch-depth: 0", workflow)

    def test_workflow_runs_unit_tests(self):
        workflow = Path(".github/workflows/tests.yml").read_text(encoding="utf-8")
        self.assertIn("python -m unittest discover -s tests -v", workflow)


if __name__ == "__main__":
    unittest.main()
