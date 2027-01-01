
from langgraph.checkpoint.memory import MemorySaver
from langgraph.graph import StateGraph, START, END

from graph.state import AgentState

from graph.nodes import (
    classify_request,
    route_request,
    retrieve_policy,
    route_after_retrieval,
    execute_tool,
    general_response,
    generate_response,
    request_manager_approval
)


def build_workflow():

    workflow = StateGraph(AgentState)

    # Register all workflow nodes
    workflow.add_node("classify_request", classify_request)
    workflow.add_node("retrieve_policy", retrieve_policy)
    workflow.add_node("execute_tool", execute_tool)
    workflow.add_node("general_response", general_response)
    workflow.add_node("request_manager_approval", request_manager_approval)
    workflow.add_node("generate_response", generate_response)

    # Starting point
    workflow.add_edge(START, "classify_request")

    # First conditional routing
    workflow.add_conditional_edges(
        "classify_request",
        route_request,
        {
            "tool": "execute_tool",
            "retrieval": "retrieve_policy",
            "both": "retrieve_policy",
            "general": "general_response"
        }
    )

    # After retrieval, decide whether a tool is also needed
    workflow.add_conditional_edges(
        "retrieve_policy",
        route_after_retrieval,
        {
            "tool": "execute_tool",
            "response": "generate_response"
        }
    )

    # Access requests require manager approval
    workflow.add_edge(
        "execute_tool",
        "request_manager_approval"
    )

    # Continue after manager approval
    workflow.add_edge(
        "request_manager_approval",
        "generate_response"
    )

    # General requests go directly to final response
    workflow.add_edge(
        "general_response",
        "generate_response"
    )

    # Finish workflow
    workflow.add_edge("generate_response", END)

    # Save workflow state for pause and resume
    checkpointer = MemorySaver()

    return workflow.compile(
        checkpointer=checkpointer
    )


"""
UPDATED WORKFLOW

START
  |
Classification Node
  |
Conditional Router
  |
  |-- Tool Request
  |       |
  |    MCP Tool
  |       |
  |    Manager Approval
  |       |
  |    Final Response
  |
  |-- Retrieval Request
  |       |
  |    Policy Retrieval
  |       |
  |    Final Response
  |
  |-- Combined Request
  |       |
  |    Policy Retrieval
  |       |
  |    MCP Tool
  |       |
  |    Manager Approval
  |       |
  |    Final Response
  |
  |-- General Request
          |
       General Response
          |
       Final Response

END
"""
