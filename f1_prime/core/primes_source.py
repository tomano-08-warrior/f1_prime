from collections.abc import Iterator
from pathlib import Path
from typing import Iterable


def iter_primes_from_file(path: Path) -> Iterator[int]:
    """
    Strumieniowo wczytuje liczby pierwsze z pliku tekstowego.

    Oczekiwany format:
    - jedna liczba na linię
      lub
    - liczby oddzielone spacją.

    TODO: zaimplementować parser.
    """
    raise NotImplementedError


def iter_primes_from_list(primes: Iterable[int]) -> Iterator[int]:
    """
    Prosty wrapper zamieniający dowolny iterowalny zbiór liczb
    pierwszych w iterator.
    """
    yield from primes
