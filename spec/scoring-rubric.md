# X-CLP Scoring Rubric

Each dimension is scored from 0 to 100.

## R_speed: Development Speed

| Score | Meaning |
|---:|---|
| 0-20 | Cannot run or cannot be delivered |
| 20-40 | Runs with heavy manual intervention |
| 40-60 | Basic workflow works |
| 60-80 | Efficient iteration path |
| 80-100 | Fast, repeatable, and automation-friendly |

## S_structure: Structural Clarity

| Score | Meaning |
|---:|---|
| 0-20 | No clear modules or file boundaries |
| 20-40 | Some grouping, but coupling is high |
| 40-60 | Basic module structure exists |
| 60-80 | Clear interfaces and directories |
| 80-100 | Architecture is easy to extend and explain |

## M_maintainability: Maintainability

| Score | Meaning |
|---:|---|
| 0-20 | Hard to debug, no logs/tests/docs |
| 20-40 | Can be fixed only by original author |
| 40-60 | Basic maintainability exists |
| 60-80 | Logs, errors, tests, and docs are usable |
| 80-100 | Maintenance is systematic and low-friction |

## E_evolvability: Evolvability

| Score | Meaning |
|---:|---|
| 0-20 | Cannot evolve without rewrite |
| 20-40 | Small extensions are possible but risky |
| 40-60 | Can add features with care |
| 60-80 | Designed for module evolution |
| 80-100 | Can become long-term ecosystem infrastructure |

## Multiplicative Warning

A high `R_speed` score cannot compensate for a near-zero `E_evolvability` score. The formula is intentionally multiplicative.
