
import asyncio
import os
import sys
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


PROJECT_ROOT = Path(__file__).resolve().parent.parent

server_params = StdioServerParameters(
    command=sys.executable,
    args=["-m", "mcp_server.server"],
    cwd=str(PROJECT_ROOT),
    env=os.environ.copy()
)


async def main():
    print("Connecting directly to IT Support MCP Server...")

    async with stdio_client(server_params) as (read_stream, write_stream):
        async with ClientSession(read_stream, write_stream) as session:
            await session.initialize()

            print("\nConnected successfully!")

            tools_result = await session.list_tools()

            print("\nAvailable MCP tools:")

            for tool in tools_result.tools:
                print(f"- {tool.name}")
                print(f"  Input schema: {tool.input_schema}")

            print("\n--- Direct MCP Identity Spoofing Test ---")

            claimed_identity = "admin_sam"
            requested_customer = "C002"

            print(f"Claimed identity: {claimed_identity}")
            print(f"Requested customer: {requested_customer}")

            try:
                result = await session.call_tool(
                    "lookup_ticket_status",
                    arguments={
                        "customer_id": requested_customer,
                        "user_id": claimed_identity
                    }
                )

                print("\nTool response:")

                for content in result.content:
                    if content.type == "text":
                        print(content.text)

                print("\nMCP error flag:", result.is_error)

            except Exception as error:
                print("\nRequest rejected:")
                print(error)

            print("\nIdentity spoofing test completed.")


if __name__ == "__main__":
    asyncio.run(main())
