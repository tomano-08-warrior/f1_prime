from f1_prime.core.context import build_local_context


def test_build_local_context_shape():
    primes = [3, 5, 7, 11, 13]
    deltas = [2, 2, 4, 2]
    deltas2 = [0, 2, -2]

    ctx = build_local_context(
        primes=primes,
        deltas=deltas,
        deltas2=deltas2,
        index_end=4,
        window_size=3,
    )

    assert ctx.prime_end == 13
    assert ctx.window_size == 3
