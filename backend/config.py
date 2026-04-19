import json
from pathlib import Path

_DIR = Path.home() / ".artcrawl"
_FILE = _DIR / "config.json"

DEFAULTS: dict = {
    "keyword": "digital art",
    "num_images": 20,
    "interval_seconds": 5,
    "safe_search": True,
}


def load() -> dict:
    if _FILE.exists():
        try:
            with open(_FILE) as f:
                return {**DEFAULTS, **json.load(f)}
        except Exception:
            pass
    return dict(DEFAULTS)


def save(cfg: dict) -> None:
    _DIR.mkdir(parents=True, exist_ok=True)
    with open(_FILE, "w") as f:
        json.dump(cfg, f, indent=2)
