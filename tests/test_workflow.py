
from langgraph.types import Command

from graph.workflow import build_workflow


def create_initial_state(request):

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


def test_access_request():

    app = build_workflow()

    config = {
        "configurable": {
            "thread_id": "access-test"
        }
    }

    # First execution: workflow should pause for approval
    result = app.invoke(
        create_initial_state(
            "I need access to company software."
        ),
        config=config
    )

    assert "__interrupt__" in result
    assert result["requires_tool"] is True
    assert result["tool_result"] is not None

    # Resume workflow with manager approval
    result = app.invoke(
        Command(
            resume={
                "decision": "approved",
                "comment": "Approved for engineering work."
            }
        ),
        config=config
    )

    assert result["approval_status"] == "approved"
    assert "approved" in result["final_response"].lower()


def test_policy_request():

    app = build_workflow()

    result = app.invoke(
        create_initial_state("Explain the company policy."),
        config={"configurable": {"thread_id": "policy-test"}}
    )

    assert result["category"] == "information_request"
    assert result["requires_retrieval"] is True
    assert len(result["retrieved_documents"]) > 0
    assert result["final_response"] != ""


def test_combined_request():

    app = build_workflow()

    config = {
        "configurable": {
            "thread_id": "combined-test"
        }
    }

    result = app.invoke(
        create_initial_state(
            "I need software access according to company policy."
        ),
        config=config
    )

    assert "__interrupt__" in result
    assert result["category"] == "access_and_policy"
    assert result["requires_tool"] is True
    assert result["requires_retrieval"] is True
    assert len(result["retrieved_documents"]) > 0

    # Resume after manager approval
    result = app.invoke(
        Command(
            resume={
                "decision": "approved",
                "comment": "Approved after policy verification."
            }
        ),
        config=config
    )

    assert result["approval_status"] == "approved"
    assert result["final_response"] != ""


def test_general_request():

    app = build_workflow()

    result = app.invoke(
        create_initial_state("Hello, I need some help."),
        config={"configurable": {"thread_id": "general-test"}}
    )

    assert result["category"] == "general_request"
    assert result["tool_result"] is not None
    assert result["final_response"] != ""
def test_rejected_access_request():

    app = build_workflow()

    config = {
        "configurable": {
            "thread_id": "rejection-test"
        }
    }

    # Submit access request
    result = app.invoke(
        create_initial_state(
            "I need access to company software."
        ),
        config=config
    )

    assert "__interrupt__" in result

    # Manager rejects the request
    result = app.invoke(
        Command(
            resume={
                "decision": "rejected",
                "comment": "Access is not required for this role."
            }
        ),
        config=config
    )

    assert result["approval_status"] == "rejected"
    assert "rejected" in result["final_response"].lower()