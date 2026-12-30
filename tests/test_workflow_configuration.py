"""Sanity checks for the lab's workflow configuration."""
import unittest
from pathlib import Path


class WorkflowConfigurationTests(unittest.TestCase):
    def test_workflow_uses_github_api_to_download_files(self):
        workflow = Path(".github/workflows/tests.yml").read_text(encoding="utf-8")
        self.assertIn("actions/github-script@v8", workflow)
        self.assertIn("github.rest.repos.getContent", workflow)
        self.assertNotIn("actions/checkout@", workflow)

    def test_workflow_runs_unit_tests(self):
        workflow = Path(".github/workflows/tests.yml").read_text(encoding="utf-8")
        self.assertIn("python -m unittest discover -s tests -v", workflow)


if __name__ == "__main__":
    unittest.main()
