from pathlib import Path
from typing import Iterable

from f1_prime.core.primes_source import iter_primes_from_file
from f1_prime.core.gaps import compute_deltas, compute_deltas2
from f1_prime.core.context import build_local_context
from f1_prime.core.phases import classify_phase, PhaseThresholds
from f1_prime.core.prediction import predict_next_gap
from f1_prime.runtime.config import RuntimeConfig
from f1_prime.runtime.runtime_logging import log_json, timestamp


def run_f1_prime_once(config: RuntimeConfig) -> None:
    """
    Jednorazowy przebieg F1_prime na ograniczonym zbiorze liczb pierwszych.

    TODO: rozbudować do pełnego loopa streamingowego.
    """
    primes = list(iter_primes_from_file(config.primes_path))
    if len(primes) < 3:
        return

    deltas = compute_deltas(primes)
    deltas2 = compute_deltas2(deltas)

    idx_end = len(primes) - 2
    context = build_local_context(
        primes=primes,
        deltas=deltas,
        deltas2=deltas2,
        index_end=idx_end,
        window_size=config.window_size,
    )

    thresholds = PhaseThresholds()
    context.phase = classify_phase(
        var_delta=context.var_delta,
        entropy=context.entropy,
        momentum=context.momentum,
        mean_delta=context.mean_delta,
        thresholds=thresholds,
    )
    context.tunnel = context.phase == "T"

    prediction = predict_next_gap(context)

    frame = {
        "ts": timestamp(),
        "prime_end": context.prime_end,
        "index_end": context.index_end,
        "phase": context.phase,
        "tunnel": context.tunnel,
        "prediction": {
            "delta_candidates": prediction.delta_candidates,
            "prime_candidates": prediction.prime_candidates,
            "confidence": prediction.confidence,
        },
    }

    log_json(frame, config.log_dir / "frames.log")
