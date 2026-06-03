from dataclasses import dataclass
from typing import Dict, Tuple


DIMENSIONS = ("R_speed", "S_structure", "M_maintainability", "E_evolvability")


@dataclass(frozen=True)
class ScoreResult:
    project_name: str
    R_speed: float
    S_structure: float
    M_maintainability: float
    E_evolvability: float
    L_code: float
    level: str
    gate: str


def clamp_score(value: float) -> float:
    """Clamp a score to the inclusive range [0, 100]."""
    return max(0.0, min(100.0, float(value)))


def compute_l_code(R_speed: float, S_structure: float, M_maintainability: float, E_evolvability: float) -> float:
    """Compute normalized X-CLP code life score."""
    r = clamp_score(R_speed) / 100.0
    s = clamp_score(S_structure) / 100.0
    m = clamp_score(M_maintainability) / 100.0
    e = clamp_score(E_evolvability) / 100.0
    return round(r * s * m * e * 100.0, 2)


def classify_score(score: float) -> Tuple[str, str]:
    """Return (level, gate) for a code life score."""
    score = clamp_score(score)
    if score < 20:
        return "Fragile", "REJECT"
    if score < 40:
        return "Script", "EXPERIMENTAL"
    if score < 60:
        return "Module", "HOLD"
    if score < 80:
        return "NEM-ready", "ADOPT"
    return "Ecosystem-ready", "CORE"


def score_from_config(config: Dict) -> ScoreResult:
    project_name = str(config.get("project_name", "unknown-project"))
    scores = config.get("scores", config)
    missing = [key for key in DIMENSIONS if key not in scores]
    if missing:
        raise ValueError(f"Missing score fields: {', '.join(missing)}")

    R = clamp_score(scores["R_speed"])
    S = clamp_score(scores["S_structure"])
    M = clamp_score(scores["M_maintainability"])
    E = clamp_score(scores["E_evolvability"])
    L = compute_l_code(R, S, M, E)
    level, gate = classify_score(L)
    return ScoreResult(project_name, R, S, M, E, L, level, gate)
