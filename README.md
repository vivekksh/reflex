# REFLEX — A Self-Correcting AI Runtime with Cognitive Memory

REFLEX is an AI infrastructure layer that governs when an intelligent system
should act, pause, or seek more information — based not only on model confidence,
but on past confidence failures.

Instead of making models smarter, REFLEX makes AI behavior safer, more cautious,
and self-aware over time.

---

## Why REFLEX Exists

Most AI systems today:
- Act immediately
- Trust their confidence blindly
- Repeat confident mistakes
- Require retraining to improve

REFLEX addresses a different question:

Should the system even act right now?

It introduces:
- Self-doubt as a first-class signal
- Memory of confidence–outcome mismatches
- Behavior change without retraining

---

## Core Concepts

### Operational Confidence (OC)
Not raw probability.

OC represents self-trust, computed from:
- Model confidence
- Historical correctness
- Penalties from past miscalibration

---

### Inaction Risk (IR)
A heuristic estimate of how dangerous it is to wait instead of acting.

Computed from:
- Severity
- Time sensitivity
- Irreversibility
- Observability gap

---

### Action Gating
REFLEX chooses one of four modes:

- ACT — proceed normally
- PAUSE — wait due to uncertainty
- QUERY — seek more information
- ACT_MONITOR — act cautiously with monitoring

---

### HERMES Memory
A cognitive memory subsystem that tracks:

- Confidence–Outcome Mismatch (COM)
- Past overconfidence failures
- Persistent miscalibration risk

This memory directly influences future confidence,
enabling self-correction.

---

## Runtime Flow

1. Model produces a decision and confidence
2. REFLEX computes Operational Confidence
3. Inaction Risk is evaluated
4. Action is gated (ACT / PAUSE / QUERY)
5. Outcome is observed (if acted)
6. HERMES updates miscalibration memory
7. Future confidence is adjusted automatically

No retraining. No gradients. No black-box learning.

---

## What Makes This Different

- Behavior changes after mistakes
- Confidence decreases after being wrong
- Past failures influence future decisions
- Fully explainable, rule-based core
- Works with any model (ML or rule-based)

REFLEX acts as a cognitive supervisor, not a predictor.

---

## Project Structure

```text
reflex/
├── runtime/
├── cognition/
├── memory/
├── demo/
├── config.py
└── run_demo.py




## How to Run

Activate virtual environment:

```bash
venv\Scripts\activate

## Run the demo
python run_demo.py