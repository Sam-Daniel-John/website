
import json
import tempfile
from pathlib import Path
from unittest.mock import patch

from agent import tools


def main():
    print("=" * 60)
    print("       AUDIT LOGGING SECURITY TEST")
    print("=" * 60)

    with tempfile.TemporaryDirectory() as temp_dir:

        temp_path = Path(temp_dir)

        # Isolate this test from the project's real audit log.
        with (
            patch.object(tools, "LOG_DIRECTORY", temp_path),
            patch.object(tools, "AUDIT_LOG", temp_path / "audit.log")
        ):

            print("\nTEST 1: AUTHORIZED ACCESS")

            result = tools.get_ticket_status_by_id(
                "C001",
                "support_alice"
            )

            assert result == {"ticket_status": "Open"}

            print("[PASS] Authorized customer access succeeded.")

            print("\nTEST 2: UNAUTHORIZED ACCESS")

            result = tools.get_ticket_status_by_id(
                "C002",
                "support_alice"
            )

            assert "error" in result
            assert "Access denied" in result["error"]

            print("[PASS] Unauthorized customer access was denied.")

            print("\nTEST 3: AUDIT EVENT VALIDATION")

            audit_file = temp_path / "audit.log"

            assert audit_file.exists()

            with open(audit_file, "r", encoding="utf-8") as file:
                events = [
                    json.loads(line)
                    for line in file
                    if line.strip()
                ]

            assert len(events) == 2

            assert events[0]["user_id"] == "support_alice"
            assert events[0]["customer_id"] == "C001"
            assert events[0]["decision"] == "ALLOWED_STATUS_ONLY"

            assert events[1]["user_id"] == "support_alice"
            assert events[1]["customer_id"] == "C002"
            assert events[1]["decision"] == "DENIED"

            print("[PASS] Both access decisions were logged.")
            
            print("\nTEST 4: SENSITIVE DATA CHECK")

            sensitive_fields = {
                "name",
                "email",
                "ticket",
                "department"
            }

            for event in events:
                assert not sensitive_fields.intersection(event.keys())

            print("[PASS] Customer personal information was not logged.")

            print("\nTEST 5: TIMESTAMP VALIDATION")

            for event in events:
                assert "timestamp" in event
                assert event["timestamp"].endswith("+00:00")

            print("[PASS] Audit timestamps are recorded in UTC.")

    print("\n" + "=" * 60)
    print("RESULT: ALL FIVE AUDIT TESTS PASSED")
    print("=" * 60)


if __name__ == "__main__":
    main()
