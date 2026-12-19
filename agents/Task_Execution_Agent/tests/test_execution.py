import tempfile
import unittest
from pathlib import Path

from execution.execution_agent import generate_task_output
from execution.action_handler import execute_task
from execution.history import save_activity, get_history
from integrations.mcp_client import prepare_platform_content

class AgentTests(unittest.TestCase):
    def test_generate_task(self):
        self.assertIn("TASK:", generate_task_output("Prepare hiring plan"))

    def test_execution_requires_approval(self):
        result = execute_task("Prepare job post", "Pending")
        self.assertEqual(result["status"], "Blocked")

    def test_approved_execution_is_simulated(self):
        result = execute_task("Prepare job post", "Approved")
        self.assertEqual(result["status"], "Completed (simulated)")

    def test_platform_drafts(self):
        drafts = prepare_platform_content("Developer", "Python experience", "Hyderabad")
        self.assertIn("LinkedIn", drafts)
        self.assertIn("Naukri", drafts)
        self.assertFalse(drafts["LinkedIn"]["published"])

    def test_history(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "history.json"
            save_activity("Task", "Pending", "Example", path)
            self.assertEqual(len(get_history(path)), 1)

if __name__ == "__main__":
    unittest.main()
