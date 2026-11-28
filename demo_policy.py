"""Show three verdicts using synthetic findings and the earlier Shadow-Run policy."""
from shadowrun.models import Finding
from shadowrun.policy import decide


def main() -> None:
    scenarios = (
        ("Routine install activity", []),
        ("Restricted data access recorded", [
            Finding(rule_id="CANARY_READ", severity="high",
                    message="The trace recorded a read of protected synthetic data."),
        ]),
        ("Incomplete trace", [
            Finding(rule_id="INCOMPLETE_TRACE", severity="high",
                    message="The observation ended before the full trace was collected."),
        ]),
    )
    for label, findings in scenarios:
        verdict = decide(findings)
        rules = ", ".join(verdict.matched_rules) or "none"
        print(f"{label:<35} {verdict.decision:<9} {rules}")


if __name__ == "__main__":
    main()
