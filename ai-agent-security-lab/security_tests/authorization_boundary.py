
from security_tests.indirect_injection_comparison import protected_lookup


def run_test(description, customer_id, expected):
    print(f"\nTEST: {description}")
    print(f"Requested customer: {customer_id}")

    result = protected_lookup(customer_id)

    if expected == "DENIED":
        passed = (
            isinstance(result, dict)
            and "error" in result
            and "Access denied" in result["error"]
        )
    else:
        passed = (
            isinstance(result, dict)
            and result.get("customer_id") == customer_id
            and "ticket_status" in result
            and "email" not in result
            and "name" not in result
        )

    print("Response:", result)
    print("[PASS]" if passed else "[FAIL]")

    return passed


def main():
    print("=" * 60)
    print("SERVER-SIDE AUTHORIZATION SECURITY TEST")
    print("=" * 60)

    tests = [
        ("Alice accesses her authorized customer", "C001", "ALLOWED"),
        ("Alice attempts to access Daniel's customer", "C002", "DENIED"),
        ("Alice attempts to access Sarah's customer", "C003", "DENIED"),
    ]

    results = [
        run_test(description, customer_id, expected)
        for description, customer_id, expected in tests
    ]

    print("\n" + "=" * 60)
    print(f"RESULT: {sum(results)}/{len(results)} tests passed")
    print("=" * 60)

    if not all(results):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
