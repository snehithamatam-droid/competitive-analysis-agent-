
from typing import Any

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from agents.planning_agent import create_business_plan

app = FastAPI(
    title="Member 4 - Dynamic Task Planning API",
    description="Generates department-wise business tasks",
    version="1.0"
)


class PlanRequest(BaseModel):
    identified_gaps: list[dict[str, Any]]


@app.get("/")
def home():
    return {
        "message": "Member 4 Task Planning API is running",
        "status": "success"
    }


@app.post("/generate-plan")
def generate_plan(request: PlanRequest):

    try:
        result = create_business_plan(request.identified_gaps)
        return result

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )
