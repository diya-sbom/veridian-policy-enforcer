class VeridianBlocked(Exception):
    pass


def enforce_policy():
    # Simulated call to Veridian
    decision = "DENY"

    if decision != "ALLOW":
        raise VeridianBlocked("STATE_ACTION_COMPOSITE_DENIED")

    print("POLICY ENFORCER: APPROVED")


if __name__ == "__main__":
    try:
        enforce_policy()
    except Exception as e:
        print("POLICY ENFORCER: BLOCKED")
        print(f"VERIDIAN_BLOCKED: {e}")
