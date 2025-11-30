from dataclasses import dataclass
from typing import List

from .context import LocalContext


@dataclass
class Prediction:
    """
    Wynik lokalnej predykcji AWGLP / F1_prime.
    """

    delta_candidates: List[int]
    prime_candidates: List[int]
    confidence: float


def predict_next_gap(context: LocalContext) -> Prediction:
    """
    Zwraca kandydatów na kolejny gap Δ_{n+1}
    oraz odpowiadające im liczby pierwsze p_{n+1}.

    To tylko placeholder – logika będzie rozwijana w oparciu o Rozdział 7–9.
    """
    if not context.deltas:
        return Prediction(delta_candidates=[], prime_candidates=[], confidence=0.0)

    # Bardzo prymitywny placeholder:
    last_gap = context.deltas[-1]
    delta_candidates = [last_gap]
    prime_candidates = [context.prime_end + last_gap]

    return Prediction(
        delta_candidates=delta_candidates,
        prime_candidates=prime_candidates,
        confidence=0.1,
    )
