from f1_prime.core.context import LocalContext
from f1_prime.core.prediction import predict_next_gap


def test_predict_next_gap_empty():
    ctx = LocalContext(
        index_end=0,
        prime_end=3,
        window_size=10,
        deltas=[],
        deltas2=[],
        mean_delta=0.0,
        var_delta=0.0,
        momentum=0.0,
        entropy=0.0,
    )
    pred = predict_next_gap(ctx)
    assert pred.delta_candidates == []
    assert pred.confidence == 0.0
