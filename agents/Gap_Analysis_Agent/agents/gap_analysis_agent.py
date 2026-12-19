import os
import json
import time
from typing import List, Literal

from dotenv import load_dotenv
from google import genai
from google.genai import errors
from pydantic import BaseModel, Field, ValidationError

from prompt import GAP_ANALYSIS_PROMPT


# ==================================================
# 1. LOAD API KEY
# ==================================================

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("GEMINI_API_KEY not found in .env file")

client = genai.Client(api_key=API_KEY)


# ==================================================
# 2. DEFINE GAP SCHEMA
# ==================================================

class Gap(BaseModel):
    gap_id: str
    department: str
    gap_type: Literal["Confirmed", "Potential"]
    problem: str
    evidence: List[str] = Field(default_factory=list)
    recommendation: str
    priority: Literal["High", "Medium", "Low"]
    confidence: Literal["High", "Medium", "Low"]


# ==================================================
# 3. DEFINE OPPORTUNITY SCHEMA
# ==================================================

class Opportunity(BaseModel):
    opportunity_id: str
    title: str
    description: str


# ==================================================
# 4. DEFINE COMPLETE OUTPUT SCHEMA
# ==================================================

class GapAnalysis(BaseModel):
    business_summary: str
    gaps: List[Gap] = Field(default_factory=list)
    opportunities: List[Opportunity] = Field(default_factory=list)


# ==================================================
# 5. GEMINI API WITH RETRY HANDLING
# ==================================================

def generate_with_retry(prompt):

    for attempt in range(3):

        try:
            response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=prompt,
                config={
                    "response_mime_type": "application/json",
                    "response_schema": GapAnalysis
                }
            )

            if not response.text:
                raise ValueError("Gemini returned an empty response")

            return response.text

        except errors.ServerError:

            if attempt == 2:
                raise

            print("Gemini server busy. Retrying...")

            time.sleep(2 ** attempt)

    raise RuntimeError("Gemini request failed after 3 attempts")


# ==================================================
# 6. MAIN GAP ANALYSIS FUNCTION
# ==================================================

def analyze_business(business_profile, competitor_report):

    # Step 1: Validate input types

    if not isinstance(business_profile, dict):
        raise TypeError(
            "Business profile must be a dictionary"
        )

    if not isinstance(competitor_report, dict):
        raise TypeError(
            "Competitor report must be a dictionary"
        )

    # Step 2: Validate business profile

    if not business_profile:
        raise ValueError(
            "Business profile cannot be empty"
        )

    # Step 3: Convert input data into JSON safely

    input_data = {
        "business_profile": business_profile,
        "competitor_report": competitor_report
    }

    try:
        business_json = json.dumps(
            input_data,
            indent=2
        )

    except (TypeError, ValueError) as e:
        raise ValueError(
            f"Input data is not JSON serializable: {e}"
        ) from e

    # Step 4: Prepare complete prompt

    full_prompt = (
        GAP_ANALYSIS_PROMPT
        + "\n\nBUSINESS DATA:\n"
        + business_json
    )

    # Step 5: Generate Gemini response

    result = generate_with_retry(full_prompt)

    # Step 6: Validate Gemini response against Pydantic schema

    try:
        analysis = GapAnalysis.model_validate_json(result)

    except ValidationError as e:
        raise ValueError(
            f"Gemini returned invalid Gap Analysis output: {e}"
        ) from e

    # Step 7: Return structured dictionary

    return analysis.model_dump()


# ==================================================
# 7. RUN AGENT INDEPENDENTLY
# ==================================================

if __name__ == "__main__":

    business_profile = {
        "business_type": "Jewellery Shop",
        "location": "Hyderabad",
        "goal": "Increase sales",
        "problem": "Low customer reach",
        "budget": 20000,
        "resources": ["2 employees"]
    }

    competitor_report = {
        "competitors": [
            {
                "name": "Competitor A",
                "marketing": "Active social media presence"
            },
            {
                "name": "Competitor B",
                "marketing": "Online product catalogue"
            }
        ]
    }

    try:
        result = analyze_business(
            business_profile,
            competitor_report
        )

        print("\n===== GAP ANALYSIS REPORT =====")

        print(
            json.dumps(
                result,
                indent=4
            )
        )

    except (TypeError, ValueError) as e:
        print("\nGap Analysis Error:", e)

    except Exception as e:
        print("\nUnexpected Error:", e)