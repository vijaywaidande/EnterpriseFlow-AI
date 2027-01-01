
"""
**LangGraph – Initial Workflow Preparation**

Worked on preparing the foundation for the LangGraph-based multi-agent workflow in EnterpriseFlow AI.

- Designed an `AgentState` structure using Python's `TypedDict`.
- Defined the shared workflow fields, including the user's request, request category, retrieval and tool requirement flags, retrieved documents, tool results, and final response.
- Understood how LangGraph uses **State, Nodes, and Edges** to manage workflow execution.
- Prepared a test to validate the structure and expected fields of the agent state.

**Current progress:** The state structure is being prepared as the foundation for connecting agent nodes and building the actual LangGraph workflow. The LangGraph execution graph has not yet been implemented.

What we have completed
1. request_agent.py – classifies employee requests.
2. test_request_agent.py – tests request classification.
3. state.py – defines the shared workflow state using TypedDict.
4. test_state.py – tests the state structure (assuming your test passed).



"""


from graph.state import AgentState


def test_agent_state_structure():

    state: AgentState = {

        "user_request": "I need software access",

        "category": "access_request",

        "requires_retrieval": False,

        "requires_tool": True,

        "retrieved_documents": [],

        "tool_result": None,

        "final_response": ""

    }

    assert state["category"] == "access_request"

    assert state["requires_tool"] is True

    assert state["tool_result"] is None

    assert state["retrieved_documents"] == []
