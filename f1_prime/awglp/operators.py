from collections.abc import Sequence
from typing import List

from f1_prime.core.gaps import compute_deltas, compute_deltas2


def D1(primes: Sequence[int]) -> List[int]:
    """
    Operator D1: różnice pierwszego rzędu Δ_n = p_{n+1} - p_n.
    """
    return compute_deltas(primes)


def D2(deltas: Sequence[int]) -> List[int]:
    """
    Operator D2: różnice drugiego rzędu Δ²_n = Δ_{n+1} - Δ_n.
    """
    return compute_deltas2(deltas)
