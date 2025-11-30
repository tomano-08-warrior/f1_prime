from collections.abc import Sequence
from typing import List


def compute_deltas(primes: Sequence[int]) -> List[int]:
    """
    Zwraca listę różnic Δ_n = p_{n+1} - p_n dla podanego ciągu liczb pierwszych.

    UWAGA: przyjmuje, że primes jest posortowane rosnąco.
    """
    return [primes[i + 1] - primes[i] for i in range(len(primes) - 1)]


def compute_deltas2(deltas: Sequence[int]) -> List[int]:
    """
    Zwraca listę różnic drugiego rzędu Δ²_n = Δ_{n+1} - Δ_n.
    """
    return [deltas[i + 1] - deltas[i] for i in range(len(deltas) - 1)]
