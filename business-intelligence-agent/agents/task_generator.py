
from datetime import date, timedelta


def calculate_priority(problem, evidence):
    """
    Determine task priority based on business problem severity.
    """

    text = (problem + " " + evidence).lower()

    high_keywords = [
        "critical",
        "severe",
        "urgent",
        "rapidly declining",
        "financial loss",
        "cash flow",
        "business shutdown",
        "unable to pay",
        "major loss"
    ]

    low_keywords = [
        "minor",
        "small improvement",
        "optional",
        "future enhancement",
        "cosmetic"
    ]

    if any(word in text for word in high_keywords):
        return "High"

    elif any(word in text for word in low_keywords):
        return "Low"

    else:
        return "Medium"


def generate_tasks(gaps):
    """
    Generate business tasks based on identified business problems.
    """

    all_tasks = []
    seen_tasks = set()

    for gap in gaps:

        # Validate each business gap
        if not isinstance(gap, dict):
            continue

        problem = gap.get("problem", "")

        if not isinstance(problem, str) or not problem.strip():
            continue

        problem = problem.strip().lower()

        recommendation = gap.get("recommendation", "")
        evidence = gap.get("evidence", "")

        # Validate recommendation and evidence
        if not isinstance(recommendation, str):
            recommendation = ""

        if not isinstance(evidence, str):
            evidence = ""

        # Skip empty problems
        if not problem:
            continue

        # Duplicate task prevention
        task_key = problem

        if task_key in seen_tasks:
            continue

        seen_tasks.add(task_key)

        # Identify the appropriate department

        if any(word in problem for word in [
            "advertising cost",
            "marketing cost",
            "promotion expense",
            "high marketing expenses"
        ]):
            department = "Marketing"
            task = "Review advertising campaigns and optimize promotional spending"
            expected_result = "Marketing budget optimization report"

        elif any(word in problem for word in [
            "cash flow", "profit", "financial loss",
            "budget shortage", "debt"
        ]):
            department = "Finance"
            task = "Analyze financial performance and prepare a recovery plan"
            expected_result = "Financial analysis and recovery plan"

        elif any(word in problem for word in [
            "marketing", "promotion", "visibility",
            "reach", "advertising", "brand awareness"
        ]):
            department = "Marketing"
            task = "Create a targeted marketing campaign"
            expected_result = "Marketing campaign with target audience"

        elif any(word in problem for word in [
            "sales", "revenue", "customer",
            "conversion", "low purchases"
        ]):
            department = "Sales"
            task = "Develop a sales improvement strategy"
            expected_result = "Documented sales improvement plan"

        elif any(word in problem for word in [
            "employee", "staff", "worker",
            "recruitment", "workforce"
        ]):
            department = "HR"
            task = "Prepare a workforce planning strategy"
            expected_result = "Workforce plan with staffing requirements"

        elif any(word in problem for word in [
            "inventory", "stock", "supply",
            "delivery", "operations"
        ]):
            department = "Operations"
            task = "Review inventory and operational processes"
            expected_result = "Operational improvement checklist"

        else:
            department = "General Management"
            task = "Investigate the business problem and prepare an action plan"
            expected_result = "Documented action plan"

        # Calculate priority dynamically
        priority = calculate_priority(problem, evidence)

        # Assign deadline based on priority
        if priority == "High":
            deadline = date.today() + timedelta(days=2)

        elif priority == "Medium":
            deadline = date.today() + timedelta(days=5)

        else:
            deadline = date.today() + timedelta(days=10)

        # Create task information
        task_data = {
            "department": department,
            "task": task,
            "problem": gap.get("problem", ""),
            "evidence": evidence,
            "recommendation": recommendation,
            "priority": priority,
            "deadline": deadline.isoformat(),
            "expected_result": expected_result,
            "status": "Pending"
        }

        all_tasks.append(task_data)

    return all_tasks
