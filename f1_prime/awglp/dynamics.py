from collections.abc import Sequence
from typing import List


def momentum_from_delta2(delta2: Sequence[int], window: int | None = None) -> float:
    """
    Przybliżone momentum widmowe jako uśredniony znak Δ².
    """
    if window is not None and len(delta2) > window:
        relevant = delta2[-window:]
    else:
        relevant = list(delta2)

    if not relevant:
        return 0.0

    s = 0
    for v in relevant:
        if v > 0:
            s += 1
        elif v < 0:
            s -= 1
    return s / len(relevant)
