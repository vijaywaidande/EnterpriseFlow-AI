from mcp.server.fastmcp import FastMCP
from uuid import uuid4


# Create MCP server
mcp = FastMCP("EnterpriseFlow-MCP-Server")


# Define an MCP tool
@mcp.tool()
def submit_access_request(
    employee_id: str,
    software_name: str,
    reason: str
) -> dict:
    """
    Submit an employee software-access request
    for manager approval.
    """

    # Validate input
    if not employee_id.strip():
        raise ValueError("Employee ID cannot be empty")

    if not software_name.strip():
        raise ValueError("Software name cannot be empty")

    if not reason.strip():
        raise ValueError("Reason cannot be empty")

    # Generate unique request ID
    request_id = str(uuid4())

    # Return request confirmation
    return {
        "request_id": request_id,
        "employee_id": employee_id,
        "software_name": software_name,
        "status": "pending_approval",
        "message": (
            "Access request submitted successfully. "
            "Manager approval is required."
        )
    }


# Start MCP server
if __name__ == "__main__":
    mcp.run(transport="stdio")