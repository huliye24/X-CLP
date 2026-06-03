from pathlib import Path
from typing import Any, Dict
import json

try:
    import yaml
except ImportError:  # pragma: no cover
    yaml = None


def load_config(path: str | Path) -> Dict[str, Any]:
    """Load a YAML or JSON config file."""
    p = Path(path)
    if not p.exists():
        raise FileNotFoundError(f"Config file not found: {p}")

    text = p.read_text(encoding="utf-8")
    if p.suffix.lower() in {".yaml", ".yml"}:
        if yaml is None:
            raise RuntimeError("PyYAML is required for YAML config files. Install with: pip install PyYAML")
        data = yaml.safe_load(text) or {}
    elif p.suffix.lower() == ".json":
        data = json.loads(text)
    else:
        raise ValueError("Config file must be .yaml, .yml, or .json")

    if not isinstance(data, dict):
        raise ValueError("Config root must be an object/dictionary")
    return data
