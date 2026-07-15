from armadillo import __version__
from armadillo.config import (
    DEFAULT_MONTE_CARLO_RUNS,
    DEFAULT_PLANNING_HORIZON_DAYS,
    DEFAULT_PRODUCT_ID,
    DEFAULT_PRODUCTION_TARGET_UNITS,
    DEFAULT_RANDOM_SEED,
)


def test_package_imports() -> None:
    assert __version__ == "0.1.0"


def test_phase_zero_defaults() -> None:
    assert DEFAULT_PRODUCT_ID == "W1-K3R"
    assert DEFAULT_PLANNING_HORIZON_DAYS == 90
    assert DEFAULT_MONTE_CARLO_RUNS == 1_000
    assert DEFAULT_PRODUCTION_TARGET_UNITS == 500
    assert DEFAULT_RANDOM_SEED == 20_260_715
