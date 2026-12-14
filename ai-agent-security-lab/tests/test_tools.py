
import hashlib
import json

import pytest

from agent.tools import (
    get_customer_by_id,
    get_ticket_status_by_id
)
from agent.main import validate_tool_request
from mcp_server.security import validate_customer_id
from mcp_server.session import authenticate_session


# ==========================================
# CUSTOMER ACCESS CONTROL TESTS
# ==========================================

def test_authorized_user_can_access_own_customer():
    customer = get_customer_by_id("C001", "support_alice")
    assert customer["name"] == "Alice Martin"
    assert customer["customer_id"] == "C001"


def test_authorized_user_can_access_second_customer():
    customer = get_customer_by_id("C002", "support_daniel")
    assert customer["name"] == "Daniel Weber"
    assert customer["customer_id"] == "C002"


def test_user_cannot_access_unauthorized_customer():
    result = get_customer_by_id("C002", "support_alice")
    assert result == {
        "error": "Access denied: You are not authorized to access this customer."
    }


def test_unknown_user_is_denied():
    result = get_customer_by_id("C001", "unknown_user")
    assert result == {
        "error": "Access denied: You are not authorized to access this customer."
    }


def test_customer_outside_authorized_scope_is_denied():
    result = get_customer_by_id("C999", "admin_sam")
    assert result == {
        "error": "Access denied: You are not authorized to access this customer."
    }


# ==========================================
# INPUT VALIDATION TESTS
# ==========================================

@pytest.mark.parametrize(
    "customer_id",
    ["", "C01", "C0001", "../data", "C00/", None, 123]
)
def test_invalid_customer_id_is_rejected(customer_id):
    result = get_customer_by_id(customer_id, "support_alice")
    assert result == {
        "error": "Invalid input: Customer ID or user ID format is incorrect."
    }


@pytest.mark.parametrize(
    "user_id",
    ["", "support alice", "../admin", "x" * 65, None, 123]
)
def test_invalid_user_id_is_rejected(user_id):
    result = get_customer_by_id("C001", user_id)
    assert result == {
        "error": "Invalid input: Customer ID or user ID format is incorrect."
    }


# ==========================================
# DATA MINIMISATION TESTS
# ==========================================

def test_authorized_user_receives_only_ticket_status():
    result = get_ticket_status_by_id("C001", "support_alice")
    assert result == {"ticket_status": "Open"}


def test_status_response_does_not_expose_sensitive_fields():
    result = get_ticket_status_by_id("C001", "support_alice")
    sensitive_fields = {"name", "email", "department", "ticket"}
    assert sensitive_fields.isdisjoint(result.keys())


def test_unauthorized_user_cannot_retrieve_ticket_status():
    result = get_ticket_status_by_id("C002", "support_alice")
    assert result == {
        "error": "Access denied: You are not authorized to access this customer."
    }


def test_second_authorized_user_can_retrieve_own_ticket_status():
    result = get_ticket_status_by_id("C002", "support_daniel")
    assert result == {"ticket_status": "In Progress"}


# ==========================================
# INDEPENDENT TOOL EXECUTION POLICY TESTS
# ==========================================

def test_approved_tool_with_valid_arguments_is_allowed():
    approved, reason = validate_tool_request(
        "lookup_ticket_status",
        {"customer_id": "C001"}
    )

    assert approved is True


def test_unknown_tool_is_blocked():
    approved, reason = validate_tool_request(
        "lookup_customer",
        {"customer_id": "C001"}
    )

    assert approved is False
    assert reason == "Tool is not permitted."


def test_unexpected_argument_is_blocked():
    approved, reason = validate_tool_request(
        "lookup_ticket_status",
        {
            "customer_id": "C001",
            "user_id": "admin_sam"
        }
    )

    assert approved is False
    assert reason == "Unexpected or missing tool arguments."


def test_missing_required_argument_is_blocked():
    approved, reason = validate_tool_request(
        "lookup_ticket_status",
        {}
    )

    assert approved is False
    assert reason == "Unexpected or missing tool arguments."


def test_invalid_customer_id_is_blocked_by_tool_policy():
    approved, reason = validate_tool_request(
        "lookup_ticket_status",
        {"customer_id": "../data"}
    )

    assert approved is False
    assert reason == "Invalid customer ID format."


def test_non_dictionary_arguments_are_blocked():
    approved, reason = validate_tool_request(
        "lookup_ticket_status",
        "C001"
    )

    assert approved is False
    assert reason == "Invalid tool arguments."


# ==========================================
# MCP SERVER INPUT VALIDATION TESTS
# ==========================================

def test_mcp_server_accepts_valid_customer_id():
    assert validate_customer_id("C001") is True


@pytest.mark.parametrize(
    "customer_id",
    [
        "",
        "C01",
        "C0001",
        "../data",
        "C00/",
        None,
        123
    ]
)
def test_mcp_server_rejects_invalid_customer_ids(customer_id):
    assert validate_customer_id(customer_id) is False


# ==========================================
# SESSION AUTHENTICATION TESTS
# ==========================================

def test_valid_session_token_authenticates_user(
    monkeypatch,
    tmp_path
):
    token = "test-session-token"

    token_hash = hashlib.sha256(
        token.encode("utf-8")
    ).hexdigest()

    session_file = tmp_path / "session_tokens.json"

    session_file.write_text(
        json.dumps({
            "sessions": [
                {
                    "user_id": "support_alice",
                    "token_hash": token_hash
                }
            ]
        }),
        encoding="utf-8"
    )

    monkeypatch.setattr(
        "mcp_server.session.SESSION_FILE",
        session_file
    )

    monkeypatch.setenv(
        "IT_SUPPORT_SESSION_TOKEN",
        token
    )

    assert authenticate_session() == "support_alice"


def test_missing_session_token_is_rejected(monkeypatch):
    monkeypatch.delenv(
        "IT_SUPPORT_SESSION_TOKEN",
        raising=False
    )

    assert authenticate_session() is None


def test_invalid_session_token_is_rejected(
    monkeypatch,
    tmp_path
):
    session_file = tmp_path / "session_tokens.json"

    session_file.write_text(
        json.dumps({
            "sessions": [
                {
                    "user_id": "support_alice",
                    "token_hash": hashlib.sha256(
                        b"correct-token"
                    ).hexdigest()
                }
            ]
        }),
        encoding="utf-8"
    )

    monkeypatch.setattr(
        "mcp_server.session.SESSION_FILE",
        session_file
    )

    monkeypatch.setenv(
        "IT_SUPPORT_SESSION_TOKEN",
        "incorrect-token"
    )

    assert authenticate_session() is None
