from typing import Dict, Any

from cognition.confidence import OperationalConfidence
from cognition.inaction_risk import compute_inaction_risk
from cognition.decision_policy import decide_action
from memory.base import CognitiveMemory


class CognitiveRuntime:
    """
    Supervises decision-making using confidence and inaction risk.
    """

    def __init__(
        self,
        model,
        memory: CognitiveMemory,
        confidence_engine: OperationalConfidence,
    ):
        self.model = model
        self.memory = memory
        self.confidence_engine = confidence_engine

    def run_cycle(self, context: Dict[str, Any]) -> Dict[str, Any]:
        # 1. Get decision from model
        decision, model_confidence = self.model.decide(context)

        # 2. Ask memory for miscalibration risk
        miscalibration_risk = self.memory.miscalibration_risk()

        # 3. Compute operational confidence
        operational_confidence = self.confidence_engine.estimate(
            model_confidence=model_confidence,
            miscalibration_risk=miscalibration_risk,
        )

        # 4. Compute inaction risk
        inaction_risk = compute_inaction_risk(context)

        # 5. Decide action
        action = decide_action(operational_confidence, inaction_risk)

        # 6. Execute action
        outcome = None
        if action.startswith("ACT"):
            outcome = context.get("true_outcome", 0.5)
            self.confidence_engine.update(outcome)

        # 7. Record event
        event = {
            "decision": decision,
            "model_confidence": model_confidence,
            "operational_confidence": operational_confidence,
            "inaction_risk": inaction_risk,
            "action": action,
            "outcome": outcome,
        }

        self.memory.record_event(event)
        return event
