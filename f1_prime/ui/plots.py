from collections.abc import Sequence
from typing import Optional

import matplotlib.pyplot as plt

from .theme import PHASE_COLORS


def plot_prime_trajectory(
    indices: Sequence[int],
    primes: Sequence[int],
    phases: Optional[Sequence[str]] = None,
) -> None:
    """
    Rysuje trajektorię p_n w funkcji n, opcjonalnie kolorując punkty fazami AWGLP.
    """
    fig, ax = plt.subplots()
    if phases is None:
        ax.plot(indices, primes, marker=".", linestyle="none")
    else:
        for n, p, ph in zip(indices, primes, phases):
            color = PHASE_COLORS.get(ph, "#9E9E9E")
            ax.plot(n, p, marker=".", linestyle="none", color=color)

    ax.set_xlabel("n")
    ax.set_ylabel("p_n")
    ax.set_title("Prime-plane trajectory")
    plt.tight_layout()
