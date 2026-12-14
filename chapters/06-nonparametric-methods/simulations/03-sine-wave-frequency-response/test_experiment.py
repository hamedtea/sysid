#!/usr/bin/env python3
"""Tests for Chapter 6 Section 6.2 simulation."""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np


COMMON_DIR = Path(__file__).resolve().parents[1]
EXPERIMENT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(COMMON_DIR))
sys.path.insert(0, str(EXPERIMENT_DIR))

from common import load_npz  # noqa: E402
from run_experiment import analyze  # noqa: E402


DATA_DIR = (
    Path(__file__).resolve().parents[4]
    / "datasets"
    / "ch06"
    / "synthetic"
    / "sine-wave-frequency-response"
)


def test_sine_frequency_estimates_are_finite() -> None:
    analysis = analyze(load_npz(DATA_DIR))
    assert analysis["parameters"]["n_frequencies"] == 5
    assert np.isfinite(analysis["diagnostics"]["magnitude_rmse"])
    assert np.isfinite(analysis["diagnostics"]["phase_rmse_rad"])


if __name__ == "__main__":
    test_sine_frequency_estimates_are_finite()
    print("Chapter 6 Section 6.2 tests passed.")

