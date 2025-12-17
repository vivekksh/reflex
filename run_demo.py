from runtime.runtime import CognitiveRuntime
from cognition.confidence import OperationalConfidence
from memory.hermes_graph import HermesGraph
from demo.toy_model import ToyDecisionModel


def main():
    model = ToyDecisionModel()
    memory = HermesGraph()
    confidence_engine = OperationalConfidence()

    runtime = CognitiveRuntime(
        model=model,
        memory=memory,
        confidence_engine=confidence_engine,
    )

    print("\n=== REFLEX + HERMES Runtime Started ===\n")

    for i in range(20):
        context = {
            "severity": 0.7,
            "time_sensitivity": 0.4,
            "irreversible": 0.5,
            "observability_gap": 0.3,
            "true_outcome": 0.0 if i < 8 else 1.0,  # force early failure
        }

        event = runtime.run_cycle(context)

        print(
            f"[Cycle {i+1:02d}] "
            f"Action={event['action']:<10} | "
            f"OC={event['operational_confidence']:<5} | "
            f"IR={event['inaction_risk']:<5} | "
            f"Outcome={event['outcome']} | "
            f"MiscalRisk={memory.miscalibration_risk()}"
        )

    print("\n=== MEMORY SUMMARY ===")
    print(memory.summarize())


if __name__ == "__main__":
    main()
