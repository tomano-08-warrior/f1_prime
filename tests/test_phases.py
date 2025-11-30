from f1_prime.core.phases import classify_phase, PhaseThresholds, PHASE_TUNNEL


def test_classify_phase_tunnel_default():
    ph = classify_phase(
        var_delta=1.0,
        entropy=0.5,
        momentum=0.0,
        mean_delta=6.0,
        thresholds=PhaseThresholds(),
    )
    assert ph == PHASE_TUNNEL
