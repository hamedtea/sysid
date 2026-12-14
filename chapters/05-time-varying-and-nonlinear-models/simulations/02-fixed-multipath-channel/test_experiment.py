"""Basic checks for Experiment 02."""

from __future__ import annotations

import importlib.util
from pathlib import Path

import numpy as np


EXPERIMENT_DIR = Path(__file__).resolve().parent
MODULE_PATH = EXPERIMENT_DIR / "run_experiment.py"
SPEC = importlib.util.spec_from_file_location("fixed_channel_experiment", MODULE_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(MODULE)


def test_fixed_channel_has_expected_taps() -> None:
    impulse, delays, coefficients = MODULE.build_fixed_channel(15.9744e9)
    assert delays.tolist() == [0, 56, 112]
    assert impulse.size == 113
    assert np.allclose(impulse[delays], coefficients)
    assert np.count_nonzero(impulse) == 3


def test_fixed_channel_is_time_invariant() -> None:
    impulse_a, delays_a, coefficients_a = MODULE.build_fixed_channel(15.9744e9)
    impulse_b, delays_b, coefficients_b = MODULE.build_fixed_channel(15.9744e9)
    assert np.array_equal(delays_a, delays_b)
    assert np.allclose(coefficients_a, coefficients_b)
    assert np.allclose(impulse_a, impulse_b)
