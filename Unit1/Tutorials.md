# Unit 1 Tutorials (worked answers)

## Tutorial 1: AI applications
| Application | Type | Reason |
|---|---|---|
| Email spam filter | Narrow AI | Does one task only |
| Voice assistant | Narrow AI | Limited set of skills |
| Recommendation system | Narrow AI | Only suggests items |

General AI (human-level across any task) and Super AI (beyond human ability) do not exist today; they are hypothetical.

## Tutorial 2: PEAS
| | Taxi driver | Medical diagnosis system |
|---|---|---|
| Performance | Safety, on-time arrival, comfort, legality, profit | Correct diagnosis, patient health, low cost |
| Environment | Roads, traffic, pedestrians, passengers, weather | Patient, hospital, medical staff |
| Actuators | Steering, accelerator, brake, horn, indicators | Screen showing questions, tests, diagnosis, treatment |
| Sensors | Cameras, GPS, speedometer, sonar | Keyboard entry of symptoms, test results |
| Agent type | Utility-based (balances several goals) | Utility-based (weighs risk, cost and benefit under uncertainty) |

## Tutorial 3: Environments and 8-puzzle
| Environment | Observable | Deterministic? | Static/Dynamic |
|---|---|---|---|
| Crossword puzzle | Fully | Deterministic | Static |
| Taxi driving | Partially | Stochastic | Dynamic |
| Poker | Partially | Stochastic | Static |

State space (first level), `_` is the blank:

```
                 1 2 3
                 4 _ 6
                 7 5 8
      /          |          |          \
  Up          Down        Left        Right
1 _ 3        1 2 3       1 2 3       1 2 3
4 2 6        4 5 6       _ 4 6       4 6 _
7 5 8        7 _ 8       7 5 8       7 5 8
```
