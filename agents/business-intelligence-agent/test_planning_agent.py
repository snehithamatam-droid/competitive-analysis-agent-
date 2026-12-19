
from agents.planning_agent import create_business_plan
import json

# Sample business problems
identified_gaps = [
    {
        "problem": "Sales revenue is rapidly declining",
        "evidence": "Sales decreased by 30% in the last quarter",
        "recommendation": "Improve sales strategies and customer engagement"
    },
    {
        "problem": "Low employee productivity",
        "evidence": "Employee productivity decreased by 20%",
        "recommendation": "Conduct employee training programs"
    },
    {
        "problem": "High advertising cost",
        "evidence": "Marketing expenses increased significantly",
        "recommendation": "Optimize advertising campaigns"
    }
]

# Generate the complete business plan
result = create_business_plan(identified_gaps)

# Display the result
print(json.dumps(result, indent=4))
