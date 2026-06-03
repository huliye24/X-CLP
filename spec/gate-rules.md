# X-CLP Gate Rules

## Gate Table

| Score | Level | Gate | Recommended Action |
|---:|---|---|---|
| 0 <= score < 20 | Fragile | REJECT | Keep in experiment folder only |
| 20 <= score < 40 | Script | EXPERIMENTAL | Use for exploration; do not merge into mainline |
| 40 <= score < 60 | Module | HOLD | Refactor before adoption |
| 60 <= score < 80 | NEM-ready | ADOPT | Accept into node module or stable branch |
| 80 <= score <= 100 | Ecosystem-ready | CORE | Treat as long-term infrastructure |

## AEP-NEM Rule

- AEP may enter with `EXPERIMENTAL` status.
- NEM should require `ADOPT` status.
- E-Chain core should require `CORE` status.

## Minimum Recommended Thresholds

| Context | Minimum Score |
|---|---:|
| One-time script | 20 |
| Internal experiment | 40 |
| Project module | 60 |
| Public package | 70 |
| Core infrastructure | 80 |
