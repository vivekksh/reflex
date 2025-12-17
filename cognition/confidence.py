from typing import List


class OperationalConfidence:
    """
    Tracks how trustworthy the system has been in the past
    and adjusts confidence accordingly.
    """

    def __init__(self):
        self.history: List[float] = []  # stores past outcomes (0–1)

    def estimate(self, model_confidence: float, miscalibration_risk: float) -> float:
        """
        Operational Confidence = self-trust-adjusted confidence.
        """

        # Base confidence from model + past reliability
        if not self.history:
            base_conf = model_confidence
        else:
            reliability = sum(self.history) / len(self.history)
            base_conf = 0.6 * model_confidence + 0.4 * reliability

        # Penalize confidence if past miscalibration risk exists
        adjusted_conf = base_conf * (1 - miscalibration_risk)

        # Clamp to [0,1]
        return round(max(0.0, min(1.0, adjusted_conf)), 3)

    def update(self, outcome: float) -> None:
        """
        Outcome must be between 0 and 1.
        """
        self.history.append(outcome)
