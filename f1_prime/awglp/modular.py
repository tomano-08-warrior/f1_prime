from collections.abc import Sequence
from typing import Dict


def residues_mod(primes: Sequence[int], m: int) -> Dict[int, int]:
    """
    Zwraca histogram klas reszt p_n (mod m).
    """
    hist: Dict[int, int] = {}
    for p in primes:
        r = p % m
        hist[r] = hist.get(r, 0) + 1
    return hist
