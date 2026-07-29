# Design Philosophy

LeLamp separates:
    Real-time control
    perception
    state estimation
    behavior
from:
    Reasoning
    memory retrieval
    LLM conversations

This ensures safe and predictable robotic behavior.

---

# Design Decisions

## Why YOLO?

YOLO provides real-time object detection with strong accuracy.

Alternative models like large vision-language models were avoided because they introduce unnecessary latency.


---

## Why a State Machine?

The lamp requires predictable behavior.

An LLM controlling motion directly could produce inconsistent actions.

The FSM guarantees safe transitions.


---

## Why SQLite?

The memory workload is structured episodic data.

A relational database provides:

- persistence
- reliability
- simple querying


---

## Why Simulation First?

Hardware development is slow.

The simulation environment allows testing:

- perception
- memory
- behavior

before physical integration.