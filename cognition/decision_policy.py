from config import OC_ACT_THRESHOLD, IR_HIGH_THRESHOLD


def decide_action(oc: float, ir: float) -> str:
    """
    Determines how the system should behave.
    """

    if oc >= OC_ACT_THRESHOLD and ir < IR_HIGH_THRESHOLD:
        return "ACT"

    if oc < OC_ACT_THRESHOLD and ir < IR_HIGH_THRESHOLD:
        return "PAUSE"

    if oc < OC_ACT_THRESHOLD and ir >= IR_HIGH_THRESHOLD:
        return "QUERY"

    return "ACT_MONITOR"
