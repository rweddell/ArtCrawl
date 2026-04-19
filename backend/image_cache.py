import hashlib
import tempfile
from pathlib import Path

import requests
from PIL import Image

_CACHE = Path(tempfile.gettempdir()) / "artcrawl"
_HEADERS = {"User-Agent": "ArtCrawl/1.0"}


def get(url: str) -> Image.Image | None:
    _CACHE.mkdir(exist_ok=True)
    key = hashlib.md5(url.encode()).hexdigest()
    path = _CACHE / f"{key}.dat"
    if not path.exists():
        try:
            r = requests.get(url, timeout=15, headers=_HEADERS)
            r.raise_for_status()
            path.write_bytes(r.content)
        except Exception:
            return None
    try:
        with Image.open(path) as img:
            return img.convert("RGB")
    except Exception:
        path.unlink(missing_ok=True)
        return None


def clear() -> None:
    for f in _CACHE.glob("*.dat"):
        f.unlink(missing_ok=True)
