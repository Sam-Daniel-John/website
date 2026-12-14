
import hashlib
import json
import os
import hmac
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent.parent
SESSION_FILE = PROJECT_ROOT / "config" / "session_tokens.json"


def authenticate_session():
    """
    Authenticate a local session using a bearer token.

    The token is supplied through the process environment.
    Only its SHA-256 hash is stored in the session configuration.
    """

    supplied_token = os.environ.get("IT_SUPPORT_SESSION_TOKEN")

    if not supplied_token:
        return None

    supplied_hash = hashlib.sha256(
        supplied_token.encode("utf-8")
    ).hexdigest()

    try:
        with open(SESSION_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)
    except (OSError, json.JSONDecodeError):
        return None

    for session in data.get("sessions", []):

        stored_hash = session.get("token_hash", "")

        if not isinstance(stored_hash, str):
            continue

        if hmac.compare_digest(supplied_hash, stored_hash):
            user_id = session.get("user_id")

            if isinstance(user_id, str) and user_id:
                return user_id

    return None
