import json
from agents.competitor_agent import run_competitor_research

report = run_competitor_research("Starbucks", "Mumbai")

print("\n===== COMPETITOR RESEARCH REPORT =====")

print(json.dumps(report, indent=4))