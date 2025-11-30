from dataclasses import dataclass

PHASE_TUNNEL = "T"
PHASE_LAMINAR = "L"
PHASE_CRITICAL = "C"
PHASE_TURBULENT = "R"
PHASE_VOID = "V"


@dataclass
class PhaseThresholds:
    """
    Progi klasyfikacji faz widma dla AWGLP.

    TODO: ustawić wartości po pierwszych eksperymentach.
    """

    tunnel_var_max: float = 3.0
    laminar_var_max: float = 7.5
    critical_var_min: float = 7.5
    critical_var_max: float = 15.0
    turbulent_var_min: float = 15.0
    void_gap_min: float = 40.0


def classify_phase(
    var_delta: float,
    entropy: float,
    momentum: float,
    mean_delta: float,
    thresholds: PhaseThresholds | None = None,
) -> str:
    """
    Zwraca fazę widma (T/L/C/R/V) na podstawie metryk lokalnych.

    TODO: dopracować heurystyki zgodnie z rozdziałem 5 AWGLP.
    """
    if thresholds is None:
        thresholds = PhaseThresholds()

    if var_delta <= thresholds.tunnel_var_max:
        return PHASE_TUNNEL
    if var_delta <= thresholds.laminar_var_max:
        return PHASE_LAMINAR
    if thresholds.critical_var_min <= var_delta <= thresholds.critical_var_max:
        return PHASE_CRITICAL
    if var_delta >= thresholds.turbulent_var_min:
        # bardzo prymitywne rozróżnienie VOID/R:
        if mean_delta >= thresholds.void_gap_min:
            return PHASE_VOID
        return PHASE_TURBULENT

    return PHASE_CRITICAL
