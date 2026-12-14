import json
from pathlib import Path


# Locate the project configuration
PROJECT_ROOT = Path(__file__).resolve().parent.parent
USERS_FILE = PROJECT_ROOT / "config" / "users.json"


def get_user(user_id: str):
    """Retrieve an active user from the identity configuration."""

    with open(USERS_FILE, "r", encoding="utf-8") as file:
        data = json.load(file)

    for user in data["users"]:
        if user["user_id"] == user_id and user["active"]:
            return user

    return None


def authorize_customer_access(user_id: str, customer_id: str):
    """Check whether a user is authorized to access a customer record."""

    user = get_user(user_id)

    if user is None:
        return False

    if customer_id not in user["allowed_customers"]:
        return False

    return True
