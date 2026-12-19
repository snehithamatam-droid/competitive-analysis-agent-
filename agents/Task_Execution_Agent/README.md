# Task Execution Agent — Member 5

A standalone starter module for the **Task Execution & Approval** responsibility
in the Autonomous Business Intelligence & Execution Agent team project.

## Scope

This package is intended to:
1. Receive a task from the task-planning module (Member 4).
2. Generate a task-specific draft.
3. Prepare recruitment announcement / job-vacancy drafts for LinkedIn and Naukri.
4. Support owner approval or rejection.
5. Block execution unless approved.
6. Return a status object and keep a local JSON activity history.

It does **not** implement the frontend, competitor research, gap analysis, or the
team's central backend/database.

## Important integration status

- `integrations/linkedin_mcp.py` and `integrations/naukri_mcp.py` currently
  prepare content drafts only.
- `integrations/mcp_client.py` is a local coordinator, **not a real MCP client**.
- No content is published to LinkedIn or Naukri. Live publishing requires
  platform-authorised API access and an actual supported integration.
- `execute_task()` records a simulated completion only. It does not perform
  external actions.

Do not provide passwords, browser cookies, or access tokens to this package.
Keep API keys in environment variables and never commit `.env`.

## Project layout

```text
Task_Execution_Agent/
├── execution/
│   ├── execution_agent.py
│   ├── approval.py
│   ├── action_handler.py
│   └── history.py
├── integrations/
│   ├── linkedin_mcp.py
│   ├── naukri_mcp.py
│   └── mcp_client.py
├── tests/
│   └── test_execution.py
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Setup

Python 3.10+ is recommended.

```bash
python -m venv .venv
```

Windows PowerShell:
```powershell
.venv\\Scripts\\Activate.ps1
python -m pip install -r requirements.txt
```

If you do not set `OPENAI_API_KEY`, task generation uses a local template.
To enable OpenAI generation, set `OPENAI_API_KEY` in your environment. Do not
paste the key into source code.

PowerShell example:
```powershell
$env:OPENAI_API_KEY="your-key"
```

## Quick usage

Run from the project root:

```python
from execution.execution_agent import generate_task_output
from execution.approval import approve_task, reject_task
from execution.action_handler import execute_task
from execution.history import save_activity, get_history
from integrations.mcp_client import prepare_platform_content

task = "Prepare a recruitment plan for two Python developers in Hyderabad"
draft = generate_task_output(task)

approval = approve_task()  # or reject_task()
result = execute_task(task, approval)

platform_drafts = prepare_platform_content(
    "Python Developer",
    "Responsibilities, skills, experience and application instructions...",
    "Hyderabad"
)

save_activity("Task execution", result["status"], task)
print(draft)
print(result)
print(platform_drafts)
print(get_history())
```

## Run tests

From the project root:

```bash
python -m unittest discover -s tests -v
```

## Team integration contract (suggested)

Member 4 can call `generate_task_output(task_text)` for each planned task.
Member 5 should return a result dictionary from `execute_task(task_text, approval_status)`.
Member 6 can persist that returned dictionary and the activity records in the
team's central database. Agree the exact payload schema with teammates before
integration; this starter package does not assume their implementation.
