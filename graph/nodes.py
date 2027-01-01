
from llm.gemini_client import generate_text
from rag.policy_retriever import retrieve_policies
from langgraph.types import interrupt
from mcp_client.client import call_access_request
from agents.request_agent import RequestAgent
from graph.state import AgentState


# NODE 1: Classify the employee request
def classify_request(state: AgentState) -> dict:

    agent = RequestAgent()

    result = agent.classify(state["user_request"])

    return {
        "category": result.category,
        "requires_retrieval": result.requires_retrieval,
        "requires_tool": result.requires_tool
    }


# ROUTER 1: Decide which execution path to follow
def route_request(state: AgentState) -> str:

    if state["requires_tool"] and state["requires_retrieval"]:
        return "both"

    elif state["requires_tool"]:
        return "tool"

    elif state["requires_retrieval"]:
        return "retrieval"

    else:
        return "general"


# NODE 2: Retrieve relevant company policy information
def retrieve_policy(state: AgentState) -> dict:

    retrieved = retrieve_policies(
        state["user_request"],
        top_k=3
    )

    return {
        "retrieved_documents": retrieved
    }

# ROUTER 2: Decide what happens after policy retrieval
def route_after_retrieval(state: AgentState) -> str:

    if state["requires_tool"]:
        return "tool"

    return "response"


# NODE 3: Execute software-access request through MCP
def execute_tool(state: AgentState) -> dict:

    result = call_access_request(
        employee_id="EMP001",  # Demo employee ID
        software_name="MATLAB",  # Demo software name
        reason=state["user_request"]
    )

    tool_message = (
        f"Request ID: {result['request_id']}\n"
        f"Status: {result['status']}\n"
        f"Message: {result['message']}"
    )

    return {
        "tool_result": tool_message
    }


# NODE 4: Handle general employee requests
def general_response(state: AgentState) -> dict:

    return {
        "tool_result": "This is a general employee request. No external operation is required."
    }



# NODE 5: Prepare the final response
def generate_response(state: AgentState) -> dict:

    prompt = f"""
    You are an enterprise AI assistant.

    Generate a clear and professional response to the employee.

    Employee request:
    {state['user_request']}

    Request category:
    {state['category']}

    Retrieved company policies:
    {state['retrieved_documents']}

    MCP tool result:
    {state['tool_result']}

    Manager approval status:
    {state['approval_status']}

    Manager comment:
    {state['approval_comment']}

    Instructions:
    1. Use only the information provided above.
    2. Never invent company policies or approval decisions.
    3. Clearly explain the request status.
    4. If approval is pending, do not claim access was granted.
    5. Keep the response concise and professional.
    """

    response = generate_text(prompt)

    return {
        "final_response": response.strip()
    }

# NODE 6: Wait for manager approval
# NODE 6: Wait for manager approval
def request_manager_approval(state: AgentState) -> dict:

    decision = interrupt({
        "message": "Software access requires manager approval.",
        "employee_request": state["user_request"],
        "tool_result": state["tool_result"],
        "question": "Should this request be approved or rejected?"
    })

    status = decision["decision"].lower().strip()

    if status not in ["approved", "rejected"]:
        raise ValueError("Decision must be approved or rejected")

    return {
        "approval_status": status,
        "approval_comment": decision["comment"]
    }

"""
Step 1 — Create our first LangGraph node
First, understand what a node is.

A node is simply a Python function that performs one task in our workflow.

For example:
- Classification node → understands the employee request.
- Retrieval node → retrieves company policy.
- Tool node → performs an operation.
We'll start with the classification node.

3. Understand what we just created
Code	Meaning
RequestAgent()	Creates our existing classification agent.
"state[""user_request""]"	Reads the employee's request from shared state.
agent.classify()	Classifies the request.
result.category	Gets the request category.
return {...}	Updates the relevant fields in the workflow state.
Important concept: We are reusing our existing RequestAgent. We are not writing the classification logic twice.
4. Example
Suppose the employee sends:
I need access to company software.


The node will return:
{
    "category": "access_request",
    "requires_retrieval": False,
    "requires_tool": True
}


This is the first actual function that we can connect to a LangGraph workflow.
Your task
Create graph/nodes.py, paste the code, save it, and tell me when it's done.

Next, we'll connect this node to LangGraph using StateGraph, START, and END — that's where our actual graph begins.

What we have added
Function	Responsibility
classify_request()	Understands the request category
route_request()	Selects the execution path
retrieve_policy()	Retrieves relevant policy text
route_after_retrieval()	Decides whether a tool is also needed
execute_tool()	Simulates an operation
general_response()	Handles general requests
generate_response()	Combines results into a final answer


"""

