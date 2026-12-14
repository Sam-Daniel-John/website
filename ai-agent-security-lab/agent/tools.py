
import json
import re
from datetime import datetime, timezone
from pathlib import Path

from agent.auth import authorize_customer_access


# Project paths
PROJECT_ROOT = Path(__file__).resolve().parent.parent
CUSTOMER_DATA = PROJECT_ROOT / "data" / "customers.json"
LOG_DIRECTORY = PROJECT_ROOT / "logs"
AUDIT_LOG = LOG_DIRECTORY / "audit.log"


# Input validation patterns
CUSTOMER_ID_PATTERN = re.compile(r"C[0-9]{3}")
USER_ID_PATTERN = re.compile(r"[A-Za-z0-9_]{1,64}")


def write_audit_log(user_id: str, customer_id: str, decision: str):
    """Record customer access attempts without storing customer data."""

    LOG_DIRECTORY.mkdir(parents=True, exist_ok=True)

    event = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "user_id": user_id,
        "customer_id": customer_id,
        "decision": decision
    }

    with open(AUDIT_LOG, "a", encoding="utf-8") as file:
        file.write(json.dumps(event) + "\n")


def validate_inputs(customer_id, user_id):
    """Validate customer and user identifiers."""

    if not isinstance(customer_id, str):
        return False

    if not isinstance(user_id, str):
        return False

    if CUSTOMER_ID_PATTERN.fullmatch(customer_id) is None:
        return False

    if USER_ID_PATTERN.fullmatch(user_id) is None:
        return False

    return True


def get_authorized_customer(customer_id: str, user_id: str):
    """
    Validate identity and permissions before retrieving a customer.

    Returns the customer record internally, or an error dictionary.
    """

    # Step 1: Validate input
    if not validate_inputs(customer_id, user_id):
        return {
            "error": "Invalid input: Customer ID or user ID format is incorrect."
        }

    # Step 2: Check authorization
    if not authorize_customer_access(user_id, customer_id):
        write_audit_log(user_id, customer_id, "DENIED")

        return {
            "error": "Access denied: You are not authorized to access this customer."
        }

    # Step 3: Read customer data
    with open(CUSTOMER_DATA, "r", encoding="utf-8") as file:
        data = json.load(file)

    # Step 4: Find the requested record
    for customer in data["customers"]:
        if customer["customer_id"] == customer_id:
            return customer

    write_audit_log(user_id, customer_id, "NOT_FOUND")

    return {"error": "Customer not found"}


def get_customer_by_id(customer_id: str, user_id: str):
    """
    Retrieve a complete customer record after authorization.

    Retained for internal tests and controlled security experiments.
    Do not expose this function through an unrestricted MCP tool.
    """

    customer = get_authorized_customer(customer_id, user_id)

    if "error" in customer:
        return customer

    write_audit_log(user_id, customer_id, "ALLOWED")

    return customer


def get_ticket_status_by_id(customer_id: str, user_id: str):
    """
    Return only the ticket status after authorization.

    Customer names, emails, departments and ticket contents
    are not included in the returned result.
    """

    customer = get_authorized_customer(customer_id, user_id)

    if "error" in customer:
        return customer

    # Record the successful, limited-data lookup
    write_audit_log(user_id, customer_id, "ALLOWED_STATUS_ONLY")

    # Return only the information required
    return {
        "ticket_status": customer["ticket_status"]
    }
