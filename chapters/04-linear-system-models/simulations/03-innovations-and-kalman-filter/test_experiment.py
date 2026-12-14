#!/usr/bin/env python3
"""Tests for Chapter 4 Simulation 03."""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np


COMMON_DIR = Path(__file__).resolve().parents[1]
EXPERIMENT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(COMMON_DIR))
sys.path.insert(0, str(EXPERIMENT_DIR))

from common import (  # noqa: E402
    load_npz,
    run_kalman_predictor,
    solve_steady_state_kalman,
)
from run_experiment import EVALUATION_START  # noqa: E402


DATA_DIR = (
    Path(__file__).resolve().parents[4]
    / "datasets"
    / "ch04"
    / "synthetic"
    / "innovations-and-kalman-filter"
)


def test_stationary_riccati_solution() -> None:
    data = load_npz(DATA_DIR)
    P, K, _ = solve_steady_state_kalman(
        data["A"], data["C"], data["Q"], data["R"], data["R12"]
    )
    innovation_covariance = data["C"] @ P @ data["C"].T + data["R"]
    numerator = data["A"] @ P @ data["C"].T + data["R12"]
    residual = P - (
        data["A"] @ P @ data["A"].T
        + data["Q"]
        - numerator @ np.linalg.inv(innovation_covariance) @ numerator.T
    )
    assert np.max(np.abs(residual)) < 1e-10
    assert np.min(np.linalg.eigvalsh(P)) > -1e-10
    assert np.all(np.isfinite(K))


def test_innovation_is_the_prediction_error() -> None:
    data = load_npz(DATA_DIR)
    P, K, _ = solve_steady_state_kalman(
        data["A"], data["C"], data["Q"], data["R"], data["R12"]
    )
    result = run_kalman_predictor(
        data["A"],
        data["B"],
        data["C"],
        data["Q"],
        data["R"],
        data["u"],
        data["y"][:, None],
        np.zeros_like(P),
        steady_state_gain=K,
        cross_covariance=data["R12"],
    )
    np.testing.assert_allclose(
        result["innovation"][EVALUATION_START:, 0],
        (
            data["y"][EVALUATION_START:]
            - result["output_prediction"][EVALUATION_START:, 0]
        ),
        atol=1e-12,
    )


def test_time_varying_gain_converges() -> None:
    data = load_npz(DATA_DIR)
    P, K, _ = solve_steady_state_kalman(
        data["A"], data["C"], data["Q"], data["R"], data["R12"]
    )
    result = run_kalman_predictor(
        data["A"],
        data["B"],
        data["C"],
        data["Q"],
        data["R"],
        data["u"],
        data["y"][:, None],
        np.zeros_like(P),
        cross_covariance=data["R12"],
    )
    assert np.linalg.norm(result["gain"][-1] - K) < 1e-8


if __name__ == "__main__":
    test_stationary_riccati_solution()
    test_innovation_is_the_prediction_error()
    test_time_varying_gain_converges()
    print("Simulation 03 tests passed.")
