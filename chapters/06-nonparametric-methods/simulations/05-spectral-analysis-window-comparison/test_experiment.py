#!/usr/bin/env python3
"""Tests for Chapter 6 Section 6.4 simulation."""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np


COMMON_DIR = Path(__file__).resolve().parents[1]
EXPERIMENT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(COMMON_DIR))
sys.path.insert(0, str(EXPERIMENT_DIR))

from common import lag_window, load_npz  # noqa: E402
from run_experiment import WINDOWS, analyze  # noqa: E402


DATA_DIR = (
    Path(__file__).resolve().parents[4]
    / "datasets"
    / "ch06"
    / "synthetic"
    / "spectral-analysis-window-comparison"
)


def test_table_6_1_windows_have_expected_shapes() -> None:
    lags = np.arange(-50, 51)
    for name in WINDOWS:
        values = lag_window(lags, 50, name.lower())
        assert np.isclose(values[50], 1.0)
        assert np.all(values >= 0.0)
        np.testing.assert_allclose(values, values[::-1])


def test_windowed_estimates_are_finite() -> None:
    results = analyze(load_npz(DATA_DIR))
    for name in WINDOWS:
        metrics = results["diagnostics"]["window_metrics"][name]
        assert metrics["finite_fraction"] == 1.0
        assert np.isfinite(metrics["magnitude_rmse"])


if __name__ == "__main__":
    test_table_6_1_windows_have_expected_shapes()
    test_windowed_estimates_are_finite()
    print("Chapter 6 Section 6.4 tests passed.")

