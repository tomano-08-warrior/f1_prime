from collections.abc import Sequence
from typing import Dict
import math


def histogram(values: Sequence[int]) -> Dict[int, int]:
    """
    Prosty histogram liczb całkowitych.
    """
    hist: Dict[int, int] = {}
    for v in values:
        hist[v] = hist.get(v, 0) + 1
    return hist


def entropy_from_hist(hist: Dict[int, int]) -> float:
    """
    Liczy entropię Shannona na podstawie histogramu.
    """
    total = sum(hist.values()) or 1
    ent = 0.0
    for count in hist.values():
        p = count / total
        ent -= p * math.log(p) if p > 0 else 0.0
    return ent
