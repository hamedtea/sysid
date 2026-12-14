"""Basic checks for Experiment 03."""

from __future__ import annotations

import importlib.util
from pathlib import Path

import numpy as np


EXPERIMENT_DIR = Path(__file__).resolve().parent
MODULE_PATH = EXPERIMENT_DIR / "run_experiment.py"
SPEC = importlib.util.spec_from_file_location("los_nlos_experiment", MODULE_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(MODULE)


def test_both_channels_have_32_delay_bins() -> None:
    h_los, taps, delays, coeffs_los = MODULE.build_32_tap_channel(15.9744e9, los=True)
    h_nlos, taps_nlos, delays_nlos, coeffs_nlos = MODULE.build_32_tap_channel(
        15.9744e9, los=False
    )
    assert taps.size == MODULE.NUM_TAPS
    assert np.array_equal(taps, taps_nlos)
    assert np.array_equal(delays, delays_nlos)
    assert coeffs_los.size == MODULE.NUM_TAPS
    assert coeffs_nlos.size == MODULE.NUM_TAPS
    assert h_los.size == h_nlos.size


def test_los_and_nlos_first_paths_are_different() -> None:
    _, _, _, coeffs_los = MODULE.build_32_tap_channel(15.9744e9, los=True)
    _, _, _, coeffs_nlos = MODULE.build_32_tap_channel(15.9744e9, los=False)
    assert np.abs(coeffs_los[0]) > 0.0
    assert np.allclose(coeffs_nlos[:4], 0.0)
    assert np.abs(coeffs_nlos[4]) > 0.0
