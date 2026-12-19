import json
from agents.gap_analysis_agent import analyze_business, GapAnalysis

# Test 6: Confirmed Gap Detection

business_profile = {
    "business_type": "Clothing Store",
    "location": "Hyderabad",
    "goal": "Increase online sales",
    "problem": "Online sales are very low",
    "budget": 30000,
    "resources": ["2 employees"],
    "online_presence": "No",
    "website": "No",
    "social_media": "No"
}

competitor_report = {
    "competitors": [
        {
            "name": "Competitor A",
            "marketing": "Active Instagram marketing and online shopping website"
        },
        {
            "name": "Competitor B",
            "marketing": "Online product catalogue and social media promotions"
        }
    ]
}

print("\n===== TEST 6: CONFIRMED GAP DETECTION =====")

# Run agent
result = analyze_business(
    business_profile,
    competitor_report
)

# Validate complete output schema
validated = GapAnalysis.model_validate(result)
assert validated.business_summary.strip(), "Business summary is empty."

# Check for at least one confirmed gap
confirmed_gaps = [
    gap for gap in validated.gaps
    if gap.gap_type == "Confirmed"
]

assert len(confirmed_gaps) > 0, "No confirmed gap detected."

# Validate every gap
for gap in validated.gaps:
    assert gap.gap_id.strip()
    assert gap.department.strip()
    assert gap.problem.strip()
    assert gap.evidence
    assert all(item.strip() for item in gap.evidence)
    assert gap.recommendation.strip()
    assert gap.priority in ["High", "Medium", "Low"]
    assert gap.confidence in ["High", "Medium", "Low"]

# Validate every opportunity
for opportunity in validated.opportunities:
    assert opportunity.opportunity_id.strip()
    assert opportunity.title.strip()
    assert opportunity.description.strip()

# Display report
print(json.dumps(validated.model_dump(), indent=4))

print("\n===== TEST 6 PASSED =====")