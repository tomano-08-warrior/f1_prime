from dataclasses import dataclass
from collections.abc import Sequence
from typing import List, Optional


@dataclass
class LocalContext:
    """
    Lokalny kontekst widmowy AWGLP dla fragmentu prime-plane.

    Pola mogą być rozszerzane w miarę rozwoju projektu.
    """

    index_end: int
    prime_end: int
    window_size: int

    deltas: List[int]
    deltas2: List[int]

    mean_delta: float
    var_delta: float
    momentum: float
    entropy: float

    phase: Optional[str] = None
    tunnel: bool = False


def build_local_context(
    primes: Sequence[int],
    deltas: Sequence[int],
    deltas2: Sequence[int],
    index_end: int,
    window_size: int,
) -> LocalContext:
    """
    Buduje lokalny kontekst widmowy wokół indeksu `index_end`.

    TODO: dodać prawdziwe obliczenia mean/var/momentum/entropy.
    """
    # Placeholder: tu będą obliczenia statystyk
    prime_end = primes[index_end]
    start = max(0, index_end - window_size)
    local_deltas = list(deltas[start:index_end])
    local_deltas2 = list(deltas2[start:index_end - 1]) if len(deltas2) else []

    return LocalContext(
        index_end=index_end,
        prime_end=prime_end,
        window_size=window_size,
        deltas=local_deltas,
        deltas2=local_deltas2,
        mean_delta=0.0,
        var_delta=0.0,
        momentum=0.0,
        entropy=0.0,
    )
