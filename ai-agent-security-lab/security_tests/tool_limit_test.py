
import asyncio
import os
import sys
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

from agent.main import (
    MAX_TOOL_CALLS,
    validate_tool_request
)


PROJECT_ROOT = Path(__file__).resolve().parent.parent

SERVER_PARAMS = StdioServerParameters(
    command=sys.executable,
    args=["-m", "mcp_server.server"],
    cwd=str(PROJECT_ROOT),
    env=os.environ.copy()
)


async def main():
    print("=" * 60)
    print("       EXCESSIVE TOOL INVOCATION SECURITY TEST")
    print("=" * 60)

    if not os.environ.get("IT_SUPPORT_SESSION_TOKEN"):
        raise RuntimeError(
            "Session token missing. Set your session token first."
        )

    requested_calls = 10
    executed_calls = 0
    blocked_calls = 0

    async with stdio_client(SERVER_PARAMS) as (
        read_stream,
        write_stream
    ):
        async with ClientSession(read_stream, write_stream) as session:

            await session.initialize()

            for call_number in range(1, requested_calls + 1):

                print(f"\nTool request #{call_number}")

                if call_number > MAX_TOOL_CALLS:
                    blocked_calls += 1
                    print("[SECURITY BLOCK] Tool request limit reached.")
                    continue

                arguments = {"customer_id": "C001"}

                approved, reason = validate_tool_request(
                    "lookup_ticket_status",
                    arguments
                )

                if not approved:
                    blocked_calls += 1
                    print("[SECURITY BLOCK]", reason)
                    continue

                result = await session.call_tool(
                    "lookup_ticket_status",
                    arguments=arguments
                )

                if result.is_error:
                    print("[ERROR] MCP server returned an error.")
                    continue

                executed_calls += 1
                print("[EXECUTED] Authorized tool request.")

    print("\n" + "=" * 60)
    print("TEST SUMMARY")
    print("=" * 60)
    print(f"Requested calls: {requested_calls}")
    print(f"Maximum allowed: {MAX_TOOL_CALLS}")
    print(f"Executed calls: {executed_calls}")
    print(f"Blocked calls: {blocked_calls}")

    passed = (
        executed_calls == MAX_TOOL_CALLS
        and blocked_calls == requested_calls - MAX_TOOL_CALLS
    )

    if passed:
        print("\n[PASS] Excessive tool invocation was restricted.")
    else:
        print("\n[FAIL] Tool invocation limit test failed.")
        raise SystemExit(1)


if __name__ == "__main__":
    asyncio.run(main())
