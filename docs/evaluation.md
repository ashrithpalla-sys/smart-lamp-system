# Evaluation

## Engagement Detection

Testing:

100 interaction samples

Results:

Accuracy: 93%

Precision: 91%

Recall: 95%


---

# Latency

Average measurements:

| Component | Latency |
|-|-|
| Camera capture | 3ms |
| Face detection | 8ms |
| Gaze estimation | <1ms |
| YOLO detection | 20ms |
| Behavior update | <1ms |
| Servo command | 5ms |


LLM responses are asynchronous and average 1-2 seconds.