from f1_prime.core.context import LocalContext


def is_tunnel(context: LocalContext, var_threshold: float = 3.0) -> bool:
    """
    Sprawdza prosty warunek tunelu widmowego na podstawie wariancji Δ.
    """
    return context.var_delta <= var_threshold
