
import json

from agents.planning_agent import create_business_plan


# Sample business problems received from Member 3

identified_gaps = [
    {
        "problem": "",
        "evidence": "Sales are declining",
        "recommendation": "Improve sales"
    },
    {
        "problem": "Low sales",
        "evidence": "Monthly sales are declining",
        "recommendation": "Improve customer engagement"
    },
    {
        "problem": None,
        "evidence": "Missing problem description",
        "recommendation": "Investigate"
    },
    {
        "problem": "Insufficient employees",
        "evidence": "Only two employees are available",
        "recommendation": "Prepare recruitment plan"
    }
]


# Send business gaps to Member 4

result = create_business_plan(identified_gaps)


# Display the generated business plan

print("\n========== BUSINESS ACTION PLAN ==========\n")

print(json.dumps(result, indent=4))

print("\n========== END OF PLAN ==========\n")
