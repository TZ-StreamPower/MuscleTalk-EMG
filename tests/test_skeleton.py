from software.acquisition.base import SyntheticSource
from software.processing.features import windows, rms
from software.classification.threshold import ThresholdClassifier, State
from software.aac_gateway.gateway import to_command


def test_pipeline_synthetic():
    src = SyntheticSource([0, 0, 0, 0, 10, -10, 10, -10])
    x = [s.value for s in src.samples()]
    f = [rms(w) for w in windows(x, 4, 4)]
    clf = ThresholdClassifier(threshold=5)
    assert [clf.classify(v) for v in f] == [State.IDLE, State.TRUE]
    assert to_command(State.TRUE) == "SELECT"


def test_reject_is_not_idle():
    assert ThresholdClassifier().classify(1.0) is State.REJECT
    assert to_command(State.REJECT) is None
