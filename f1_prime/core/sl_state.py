from dataclasses import dataclass
from typing import Dict


@dataclass
class SLState:
    """
    Stan "splątania widmowego" (Q_SL) dla danego okna.

    To reprezentacja statystyczna lokalnego widma:
    - histogram Δ,
    - histogram Δ²,
    - momentum,
    - stabilność,
    - entropia,
    - przydzielona faza.
    """

    window: int
    hist_delta: Dict[int, int]
    hist_delta2: Dict[int, int]
    momentum: float
    stability: float
    entropy: float
    phase: str


def build_sl_state(context) -> SLState:
    """
    Tworzy obiekt SLState na podstawie LocalContext.

    TODO: podłączyć realne histogramy i metryki.
    """
    return SLState(
        window=context.window_size,
        hist_delta={},
        hist_delta2={},
        momentum=context.momentum,
        stability=context.var_delta,
        entropy=context.entropy,
        phase=context.phase or "",
    )
