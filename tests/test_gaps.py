from f1_prime.core.gaps import compute_deltas, compute_deltas2


def test_compute_deltas_basic():
    primes = [3, 5, 7, 11]
    deltas = compute_deltas(primes)
    assert deltas == [2, 2, 4]


def test_compute_deltas2_basic():
    deltas = [2, 2, 4]
    deltas2 = compute_deltas2(deltas)
    assert deltas2 == [0, 2]
