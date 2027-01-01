from uuid import uuid4
from typing import Literal

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from langgraph.types import Command
from graph.workflow import build_workflow


# Create FastAPI application
app = FastAPI(
    title="EnterpriseFlow AI",
    description="Agentic Enterprise Workflow Automation System",
    version="1.0.0"
)


# Build LangGraph workflow
workflow = build_workflow()


# Employee request model
class EmployeeRequest(BaseModel):
    user_request: str


# Manager approval model
class ApprovalRequest(BaseModel):
    decision: Literal["approved", "rejected"]
    comment: str


# Create initial workflow state
def create_initial_state(request: str):

    return {
        "user_request": request,
        "category": "",
        "requires_retrieval": False,
        "requires_tool": False,
        "retrieved_documents": [],
        "tool_result": None,
        "approval_status": "",
        "approval_comment": "",
        "final_response": ""
    }


# Check API status
@app.get("/")
def home():

    return {
        "message": "EnterpriseFlow AI API is running!",
        "status": "healthy"
    }


# Submit employee request
@app.post("/requests")
def submit_request(request: EmployeeRequest):

    if not request.user_request.strip():
        raise HTTPException(
            status_code=400,
            detail="Request cannot be empty."
        )

    thread_id = str(uuid4())

    config = {
        "configurable": {
            "thread_id": thread_id
        }
    }

    try:

        result = workflow.invoke(
            create_initial_state(request.user_request),
            config=config
        )

        interruptions = result.get("__interrupt__", [])

        if interruptions:

            return {
                "thread_id": thread_id,
                "status": "pending_approval",
                "approval_required": True,
                "approval_details": interruptions[0].value
            }

        return {
            "thread_id": thread_id,
            "status": "completed",
            "approval_required": False,
            "response": result["final_response"]
        }

    except Exception as error:

        raise HTTPException(
            status_code=500,
            detail=str(error)
        )


# Manager approves or rejects request
@app.post("/requests/{thread_id}/approval")
def process_approval(
    thread_id: str,
    approval: ApprovalRequest
):

    config = {
        "configurable": {
            "thread_id": thread_id
        }
    }

    try:

        result = workflow.invoke(
            Command(
                resume={
                    "decision": approval.decision,
                    "comment": approval.comment
                }
            ),
            config=config
        )

        return {
            "thread_id": thread_id,
            "approval_status": result["approval_status"],
            "response": result["final_response"]
        }

    except Exception as error:

        raise HTTPException(
            status_code=400,
            detail=str(error)
        )