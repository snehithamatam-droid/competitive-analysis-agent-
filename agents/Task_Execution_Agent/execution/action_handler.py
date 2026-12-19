"""Approval-gated execution tracker.

This starter implementation records a simulated completion only. It does not
publish content or modify external platforms.
"""
from datetime import datetime, timezone

def execute_task(task: str, approval_status: str) -> dict:
    if not isinstance(task, str) or not task.strip():
        raise ValueError("task must be a non-empty string")
    if approval_status != "Approved":
        return {
            "status": "Blocked",
            "message": "Execution blocked: owner approval is required.",
            "task": task,
        }
    return {
        "status": "Completed (simulated)",
        "message": "Approved task recorded by the prototype; no external action was taken.",
        "task": task,
        "completed_at": datetime.now(timezone.utc).isoformat(),
    }
