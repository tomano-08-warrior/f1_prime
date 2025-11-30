from dataclasses import dataclass
from pathlib import Path


@dataclass
class RuntimeConfig:
    """
    Konfiguracja runtime F1_prime.

    TODO: docelowo wczytywana z pliku YAML/JSON.
    """

    primes_path: Path
    window_size: int = 500
    log_dir: Path = Path("logs")
    ui_enabled: bool = True
