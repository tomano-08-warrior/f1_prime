from pathlib import Path
import json
from datetime import datetime
from typing import Any


def log_json(obj: dict[str, Any], path: Path) -> None:
    """
    Zapisuje obiekt JSON do pliku, tworząc katalog jeśli trzeba.
    """
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as f:
        f.write(json.dumps(obj, ensure_ascii=False) + "\n")


def timestamp() -> str:
    """
    Zwraca znacznik czasu ISO8601.
    """
    return datetime.utcnow().isoformat()
