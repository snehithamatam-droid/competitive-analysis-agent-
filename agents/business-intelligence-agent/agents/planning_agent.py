
from agents.gemini_planner import generate_ai_tasks


def create_business_plan(identified_gaps):

    # Step 1: Validate input
    if not isinstance(identified_gaps, list):
        raise ValueError("Business gaps must be provided as a list")

    # Step 2: Handle empty input
    if not identified_gaps:
        return {
            "status": "success",
            "message": "No business gaps identified",
            "total_tasks": 0,
            "departments": [],
            "tasks": []
        }

    # Step 3: Generate tasks using Gemini AI
    tasks = generate_ai_tasks(identified_gaps)

    # Step 4: Identify relevant departments
    departments = sorted(set(
        task["department"] for task in tasks
    ))

    # Step 5: Prepare final business plan
    business_plan = {
        "status": "success",
        "total_tasks": len(tasks),
        "departments": departments,
        "tasks": tasks
    }

    # Step 6: Return business plan
    return business_plan
