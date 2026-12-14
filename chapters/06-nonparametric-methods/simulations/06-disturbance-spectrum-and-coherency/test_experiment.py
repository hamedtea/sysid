#!/usr/bin/env python3
"""Tests for Chapter 6 Section 6.5 simulation."""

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
    / "disturbance-spectrum-and-coherency"
)


def test_residual_and_coherency_diagnostics_are_finite() -> None:
    results = analyze(load_npz(DATA_DIR))
    diagnostics = results["diagnostics"]
    assert np.isfinite(diagnostics["residual_rmse_against_known_disturbance"])
    assert np.isfinite(diagnostics["residual_disturbance_correlation"])
    assert 0.0 <= diagnostics["coherency_min"] <= 1.0
    assert 0.0 <= diagnostics["coherency_max"] <= 1.0


if __name__ == "__main__":
    test_residual_and_coherency_diagnostics_are_finite()
    print("Chapter 6 Section 6.5 tests passed.")

