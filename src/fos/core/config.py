from pathlib import Path
import yaml
from typing import Any, Dict

def load_yaml(path: str | Path) -> Dict[str, Any]:
    p = Path(path)
    if not p.exists():
        raise FileNotFoundError(f"Config not found: {p}")
    with p.open("r", encoding="utf-8") as f:
        return yaml.safe_load(f) or {}

def load_config(config_dir: str | Path) -> dict:
    """Loads standard FOS config files if present (accounts, categorization, importers, fava)."""
    base = Path(config_dir)
    cfg = {}
    for name in ("accounts", "categorization", "importers", "fava"):
        f = base / f"{name}.yaml"
        if f.exists():
            cfg[name] = load_yaml(f)
    return cfg
