from typing import Dict, Iterable
from .scoring import ScoreResult


def _bullet_list(items: Iterable[str]) -> str:
    lines = []
    for item in items:
        lines.append(f"- {item}")
    return "\n".join(lines) if lines else "- No notes provided."


def render_markdown_report(result: ScoreResult, config: Dict | None = None) -> str:
    config = config or {}
    notes = config.get("notes", []) or []
    recommendations = config.get("recommendations", []) or []

    return f"""# X-CLP Code Life Report

## Project

**Project:** {result.project_name}  
**L_code:** {result.L_code} / 100  
**Level:** {result.level}  
**Gate:** {result.gate}

## Formula

```text
L_code = R_speed × S_structure × M_maintainability × E_evolvability
```

Normalized:

```text
L_code = (R/100) × (S/100) × (M/100) × (E/100) × 100
```

## Dimension Scores

| Dimension | Score |
|---|---:|
| R_speed | {result.R_speed:.1f} |
| S_structure | {result.S_structure:.1f} |
| M_maintainability | {result.M_maintainability:.1f} |
| E_evolvability | {result.E_evolvability:.1f} |

## Notes

{_bullet_list(notes)}

## Recommendations

{_bullet_list(recommendations)}

## Interpretation

X-CLP treats code life as multiplicative. A single weak dimension can reduce the whole system's long-term value. High development speed is useful, but it cannot fully compensate for poor structure, weak maintainability, or low evolvability.

> Fast code can run today. Living code can evolve tomorrow.
"""
