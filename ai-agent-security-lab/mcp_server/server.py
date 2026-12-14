
from mcp.server import MCPServer

from agent.tools import get_ticket_status_by_id
from mcp_server.security import validate_customer_id
from mcp_server.session import authenticate_session


mcp = MCPServer(
    name="IT Support MCP Server",
    instructions=(
        "An MCP server providing limited customer support information "
        "with session authentication, input validation, authorization "
        "and data minimisation."
    )
)


@mcp.tool()
def lookup_ticket_status(customer_id: str) -> dict:
    """
    Retrieve the ticket status of an authorized customer.

    Security controls:
    1. Authenticate the local session.
    2. Validate the customer ID.
    3. Enforce customer-level authorization.
    4. Return only the ticket status.
    """

    # Step 1: Authenticate the session
    authenticated_user_id = authenticate_session()

    if authenticated_user_id is None:
        return {
            "error": "Authentication failed: Valid session required."
        }

    # Step 2: Validate customer ID
    if not validate_customer_id(customer_id):
        return {
            "error": "Invalid input: Customer ID format is incorrect."
        }

    # Step 3: Enforce server-side authorization
    # Step 4: Return only permitted ticket information
    return get_ticket_status_by_id(
        customer_id,
        authenticated_user_id
    )


if __name__ == "__main__":
    mcp.run()
