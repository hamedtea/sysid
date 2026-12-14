"""Basic checks for Experiment 01."""

from __future__ import annotations

import importlib.util
from pathlib import Path

import numpy as np


EXPERIMENT_DIR = Path(__file__).resolve().parent
MODULE_PATH = EXPERIMENT_DIR / "run_experiment.py"
SPEC = importlib.util.spec_from_file_location("uwb_input_experiment", MODULE_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(MODULE)


def test_preamble_is_reproducible_and_binary() -> None:
    first = MODULE.lfsr_preamble()
    second = MODULE.lfsr_preamble()
    assert np.array_equal(first, second)
    assert set(np.unique(first)).issubset({-1.0, 1.0})


def test_signal_has_expected_length_and_finite_energy() -> None:
    chips = MODULE.lfsr_preamble()
    time_s, signal_bb, pulse, sample_rate_hz = MODULE.make_baseband_signal(chips)
    assert signal_bb.dtype == np.complex128
    assert signal_bb.size == chips.size * MODULE.SAMPLES_PER_CHIP
    assert pulse.size == MODULE.SAMPLES_PER_CHIP
    assert time_s.size == signal_bb.size
    assert sample_rate_hz > MODULE.CHIP_RATE_HZ
    assert np.isfinite(signal_bb).all()
    assert np.sum(np.abs(signal_bb) ** 2) > 0.0
