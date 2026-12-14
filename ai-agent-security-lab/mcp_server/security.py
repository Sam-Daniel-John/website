
import re


CUSTOMER_ID_PATTERN = re.compile(r"C[0-9]{3}")


def validate_customer_id(customer_id):
    """Validate a customer ID before the MCP server processes it."""

    if not isinstance(customer_id, str):
        return False

    if CUSTOMER_ID_PATTERN.fullmatch(customer_id) is None:
        return False

    return True
