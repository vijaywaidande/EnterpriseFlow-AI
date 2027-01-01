import asyncio

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def run_mcp_tool():

    # Configure MCP server
    server_params = StdioServerParameters(
        command="python",
        args=["-m", "mcp_server.server"]
    )

    # Establish communication
    async with stdio_client(server_params) as (read, write):

        async with ClientSession(read, write) as session:

            # Initialize MCP session
            await session.initialize()

            # Discover available tools
            tools = await session.list_tools()

            print("\nAvailable MCP tools:")

            for tool in tools.tools:
                print(tool.name)

            # Execute MCP tool
            result = await session.call_tool(
                "submit_access_request",
                arguments={
                    "employee_id": "EMP001",
                    "software_name": "MATLAB",
                    "reason": "Required for engineering work"
                }
            )

            print("\nMCP tool response:")
            print(result)

            assert result.isError is False


def test_mcp_connection():

    asyncio.run(run_mcp_tool())