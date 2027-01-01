import asyncio
import json
import sys

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def run_access_request(employee_id, software_name, reason):

    # Configure the MCP server
    server_params = StdioServerParameters(
        command=sys.executable,
        args=["-m", "mcp_server.server"]
    )

    # Connect to the MCP server
    async with stdio_client(server_params) as (read, write):

        async with ClientSession(read, write) as session:

            # Initialize MCP connection
            await session.initialize()

            # Call the MCP tool
            result = await session.call_tool(
                "submit_access_request",
                arguments={
                    "employee_id": employee_id,
                    "software_name": software_name,
                    "reason": reason
                }
            )

            if result.isError:
                raise RuntimeError("MCP tool execution failed")

            # Convert returned JSON text into a Python dictionary
            return json.loads(result.content[0].text)


def call_access_request(employee_id, software_name, reason):

    return asyncio.run(
        run_access_request(employee_id, software_name, reason)
    )