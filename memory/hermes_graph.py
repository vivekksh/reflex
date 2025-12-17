from memory.base import CognitiveMemory


class HermesGraph(CognitiveMemory):
    """
    HERMES Memory v1
    Tracks confidence–outcome mismatch to penalize overconfidence.
    """

    def __init__(self):
        self.events = []
        self.miscalibration_scores = []

    def record_event(self, event):
        """
        Stores event and updates miscalibration memory.
        """
        self.events.append(event)

        oc = event["operational_confidence"]
        outcome = event["outcome"]

        # Only evaluate when action was taken
        if outcome is not None:
            com = abs(oc - outcome)

            # Track only significant miscalibration
            if com >= 0.6:
                self.miscalibration_scores.append(com)

    def miscalibration_risk(self) -> float:
        """
        Returns risk based on past confidence failures.
        """
        if not self.miscalibration_scores:
            return 0.0

        # Average past miscalibration, capped at 1.0
        risk = sum(self.miscalibration_scores) / len(self.miscalibration_scores)
        return round(min(1.0, risk), 3)

    def summarize(self):
        return {
            "total_events": len(self.events),
            "miscalibration_events": len(self.miscalibration_scores),
            "avg_miscalibration": (
                round(
                    sum(self.miscalibration_scores) / len(self.miscalibration_scores),
                    3,
                )
                if self.miscalibration_scores
                else 0.0
            ),
        }
