from pathlib import Path
from typing import Dict, Iterable

SOURCE_SUFFIXES = {".py", ".js", ".ts", ".tsx", ".jsx", ".go", ".rs", ".java", ".cpp", ".c", ".h", ".hpp"}
IGNORE_DIRS = {".git", "__pycache__", "node_modules", ".venv", "venv", "dist", "build", ".pytest_cache"}


def iter_source_files(root: Path) -> Iterable[Path]:
    for path in root.rglob("*"):
        if any(part in IGNORE_DIRS for part in path.parts):
            continue
        if path.is_file() and path.suffix.lower() in SOURCE_SUFFIXES:
            yield path


def simple_static_audit(project_path: str | Path) -> Dict:
    """Run a lightweight static audit.

    This is intentionally simple in v0.1. It gives rough signals, not a final truth.
    """
    root = Path(project_path)
    if not root.exists():
        raise FileNotFoundError(f"Project path not found: {root}")

    files = list(iter_source_files(root))
    total_lines = 0
    long_files = []
    very_long_files = []

    for file in files:
        try:
            line_count = len(file.read_text(encoding="utf-8", errors="ignore").splitlines())
        except Exception:
            line_count = 0
        total_lines += line_count
        if line_count > 300:
            long_files.append(str(file.relative_to(root)))
        if line_count > 800:
            very_long_files.append(str(file.relative_to(root)))

    has_tests = any(part == "tests" for file in root.rglob("*") for part in file.parts)
    has_readme = (root / "README.md").exists()
    has_pyproject = (root / "pyproject.toml").exists()
    has_github_actions = (root / ".github" / "workflows").exists()

    return {
        "source_file_count": len(files),
        "total_source_lines": total_lines,
        "long_files_over_300_lines": long_files,
        "very_long_files_over_800_lines": very_long_files,
        "has_tests_dir": has_tests,
        "has_readme": has_readme,
        "has_pyproject": has_pyproject,
        "has_github_actions": has_github_actions,
    }


def estimate_scores_from_audit(audit: Dict) -> Dict:
    """Create a rough score estimate from simple static audit signals."""
    R = 60.0
    S = 70.0
    M = 55.0
    E = 55.0

    if audit["has_readme"]:
        M += 8
    if audit["has_tests_dir"]:
        M += 12
        E += 8
    if audit["has_pyproject"]:
        S += 5
        E += 5
    if audit["has_github_actions"]:
        M += 5
        E += 7

    S -= min(25, len(audit["long_files_over_300_lines"]) * 4)
    S -= min(25, len(audit["very_long_files_over_800_lines"]) * 8)
    M -= min(20, len(audit["very_long_files_over_800_lines"]) * 5)

    return {
        "R_speed": max(0, min(100, R)),
        "S_structure": max(0, min(100, S)),
        "M_maintainability": max(0, min(100, M)),
        "E_evolvability": max(0, min(100, E)),
    }
