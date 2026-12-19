"""Generate task-specific drafts. Uses OpenAI when configured; otherwise a safe local template."""
import os

def generate_task_output(task: str) -> str:
    if not isinstance(task, str) or not task.strip():
        raise ValueError("task must be a non-empty string")

    api_key = os.getenv("OPENAI_API_KEY")
    if api_key:
        try:
            from openai import OpenAI
            client = OpenAI(api_key=api_key)
            response = client.responses.create(
                model=os.getenv("OPENAI_MODEL", "gpt-4.1-mini"),
                input=[
                    {"role": "system", "content":
                     "You are a business task execution assistant. Produce a practical, "
                     "truthful draft with assumptions and items requiring owner verification. "
                     "Do not claim to have performed external actions."},
                    {"role": "user", "content": task}
                ],
            )
            return response.output_text
        except ImportError as exc:
            raise RuntimeError(
                "OPENAI_API_KEY is set, but the openai package is not installed. "
                "Install requirements.txt or remove the key to use template mode."
            ) from exc

    return (
        f"TASK: {task.strip()}\\n\\n"
        "PROPOSED OUTPUT\\n"
        "1. Objective: Clarify the intended business outcome.\\n"
        "2. Suggested action: Prepare a draft plan relevant to the task.\\n"
        "3. Checks: Verify facts, owners, dates, budget, and required permissions.\\n"
        "4. Approval: Obtain business-owner approval before any external action.\\n"
        "5. Execution: Record completion only after the authorised action is confirmed.\\n"
        "\\nNote: This is a starter draft, not evidence that an action has been performed."
    )
