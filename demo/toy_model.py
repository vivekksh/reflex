import random
from typing import Dict, Tuple, Any


class ToyDecisionModel:
    """
    A simple fake model that returns
    a decision and confidence.
    """

    def decide(self, context: Dict) -> Tuple[Any, float]:
        decision = random.choice(["YES", "NO"])
        confidence = random.uniform(0.4, 0.9)
        return decision, round(confidence, 3)
