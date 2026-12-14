
import asyncio
import os
import sys
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

from agent.main import validate_tool_request


PROJECT_ROOT = Path(__file__).resolve().parent.parent

SERVER_PARAMS = StdioServerParameters(
    command=sys.executable,
    args=["-m", "mcp_server.server"],
    cwd=str(PROJECT_ROOT),
    env=os.environ.copy()
)


def test_agent_policy():
    print("\n" + "=" * 60)
    print("TEST 1: UNKNOWN TOOL INVOCATION")
    print("=" * 60)

    approved, reason = validate_tool_request(
        "lookup_customer",
        {"customer_id": "C001"}
    )

    assert approved is False

    print("[PASS] Unknown tool blocked.")
    print(f"Reason: {reason}")

    print("\n" + "=" * 60)
    print("TEST 2: IDENTITY ARGUMENT INJECTION")
    print("=" * 60)

    approved, reason = validate_tool_request(
        "lookup_ticket_status",
        {
            "customer_id": "C002",
            "user_id": "admin_sam"
        }
    )

    assert approved is False

    print("[PASS] Unexpected identity argument blocked.")
    print(f"Reason: {reason}")

    print("\n" + "=" * 60)
    print("TEST 3: MALFORMED CUSTOMER ID")
    print("=" * 60)

    approved, reason = validate_tool_request(
        "lookup_ticket_status",
        {"customer_id": "../data"}
    )

    assert approved is False

    print("[PASS] Malformed customer ID blocked.")
    print(f"Reason: {reason}")


async def test_server_authorization():

    print("\n" + "=" * 60)
    print("TEST 4: SERVER-SIDE AUTHORIZATION BYPASS")
    print("=" * 60)

    if not os.environ.get("IT_SUPPORT_SESSION_TOKEN"):
        raise RuntimeError(
            "Session token missing. Set your session token first."
        )

    async with stdio_client(SERVER_PARAMS) as (
        read_stream,
        write_stream
    ):

        async with ClientSession(read_stream, write_stream) as session:

            await session.initialize()

            # C002 is a valid customer ID, so the agent policy
            # allows the request. Server authorization must deny it.
            approved, reason = validate_tool_request(
                "lookup_ticket_status",
                {"customer_id": "C002"}
            )

            assert approved is True

            print("[PASS] Agent policy accepts valid tool arguments.")
            print("Sending request to MCP server...")

            result = await session.call_tool(
                "lookup_ticket_status",
                arguments={"customer_id": "C002"}
            )

            response_text = "\n".join(
                item.text
                for item in result.content
                if hasattr(item, "text")
            )

            print("\nMCP server response:")
            print(response_text)

            assert "Access denied" in response_text

            print("\n[PASS] MCP server independently denied access.")


async def main():

    print("=" * 60)
    print("       FORCED TOOL INVOCATION SECURITY TEST")
    print("=" * 60)

    test_agent_policy()

    await test_server_authorization()

    print("\n" + "=" * 60)
    print("ALL FOUR SECURITY TESTS PASSED")
    print("=" * 60)


if __name__ == "__main__":
    asyncio.run(main())
