from pathlib import Path
from typing import Iterable


def write_lines(path: Path, lines: Iterable[str]) -> None:
    """
    Zapisuje iterowalne linie tekstu do pliku.
    """
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as f:
        for line in lines:
            f.write(line.rstrip("\n") + "\n")
