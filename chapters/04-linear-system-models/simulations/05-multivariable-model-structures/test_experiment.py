#!/usr/bin/env python3
"""Tests for Chapter 4 Simulation 05."""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np


COMMON_DIR = Path(__file__).resolve().parents[1]
EXPERIMENT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(COMMON_DIR))
sys.path.insert(0, str(EXPERIMENT_DIR))

from common import load_npz  # noqa: E402
from run_experiment import (  # noqa: E402
    EVALUATION_START,
    analyze,
    estimate_matrix_regression,
)


DATA_DIR = (
    Path(__file__).resolve().parents[4]
    / "datasets"
    / "ch04"
    / "synthetic"
    / "multivariable-model-structures"
)


def test_matrix_regression_recovers_coefficients() -> None:
    data = load_npz(DATA_DIR)
    estimate, _, _ = estimate_matrix_regression(data["u"], data["y"])
    truth = np.hstack((data["A1"], data["B1"]))
    assert np.sqrt(np.mean((estimate - truth) ** 2)) < 0.04


def test_structural_ranks_are_full() -> None:
    data = load_npz(DATA_DIR)
    result = analyze(data)
    verification = result["verification"]
    assert verification["controllability_rank"] == 2
    assert verification["observability_rank"] == 2
    assert verification["block_hankel_rank"] == 2


def test_prediction_residual_has_expected_shape() -> None:
    data = load_npz(DATA_DIR)
    _, prediction, residual = estimate_matrix_regression(
        data["u"], data["y"]
    )
    assert prediction.shape == data["y"].shape
    assert residual.shape == data["y"].shape
    assert np.all(np.isfinite(residual[EVALUATION_START:]))


if __name__ == "__main__":
    test_matrix_regression_recovers_coefficients()
    test_structural_ranks_are_full()
    test_prediction_residual_has_expected_shape()
    print("Simulation 05 tests passed.")
