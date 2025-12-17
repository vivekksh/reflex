from typing import Dict


def compute_inaction_risk(context: Dict) -> float:
    """
    Estimates how dangerous it is to WAIT instead of acting.
    All values must be in [0,1].
    """

    severity = context.get("severity", 0.5)
    time_sensitivity = context.get("time_sensitivity", 0.5)
    irreversible = context.get("irreversible", 0.5)
    observability_gap = context.get("observability_gap", 0.5)

    risk = (
        0.3 * severity +
        0.3 * time_sensitivity +
        0.2 * irreversible +
        0.2 * observability_gap
    )

    return round(max(0.0, min(1.0, risk)), 3)
