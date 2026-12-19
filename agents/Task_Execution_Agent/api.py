
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional

from execution.execution_agent import generate_task_output
from execution.action_handler import execute_task
from execution.history import save_activity, get_history

app = FastAPI(
    title="GROW MATE Task Execution API",
    version="1.0"
)


class TaskRequest(BaseModel):
    task: str
    approval_status: Optional[str] = "Pending"


@app.get("/")
def home():
    return {
        "status": "success",
        "message": "GROW MATE Task Execution Agent is running"
    }


@app.post("/generate-output")
def generate_output(request: TaskRequest):
    try:
        output = generate_task_output(request.task)
        save_activity(
            request.task,
            "Draft Generated",
            output
        )
        return {
            "status": "success",
            "output": output
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/execute")
def execute(request: TaskRequest):
    try:
        result = execute_task(
            request.task,
            request.approval_status
        )

        save_activity(
            request.task,
            result["status"],
            result["message"]
        )

        return result

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/history")
def history():
    return {
        "status": "success",
        "activities": get_history()
    }
