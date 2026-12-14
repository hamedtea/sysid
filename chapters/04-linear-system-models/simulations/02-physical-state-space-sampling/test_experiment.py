#!/usr/bin/env python3
"""Tests for Chapter 4 Simulation 02."""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np


COMMON_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(COMMON_DIR))

from common import (  # noqa: E402
    euler_discretization,
    exact_zero_order_hold,
    load_npz,
)


DATA_DIR = (
    Path(__file__).resolve().parents[4]
    / "datasets"
    / "ch04"
    / "synthetic"
    / "physical-state-space-sampling"
)
PERIOD_TAGS = {"0.1": "0p1", "0.5": "0p5"}


def test_stored_discrete_matrices_follow_theory() -> None:
    data = load_npz(DATA_DIR)
    for period, tag in PERIOD_TAGS.items():
        sample_period = float(period)
        exact_A, exact_B = exact_zero_order_hold(
            data["F"], data["G"], sample_period
        )
        euler_A, euler_B = euler_discretization(
            data["F"], data["G"], sample_period
        )
        np.testing.assert_allclose(data[f"A_exact_{tag}"], exact_A, atol=1e-12)
        np.testing.assert_allclose(data[f"B_exact_{tag}"], exact_B, atol=1e-12)
        np.testing.assert_allclose(data[f"A_euler_{tag}"], euler_A, atol=1e-12)
        np.testing.assert_allclose(data[f"B_euler_{tag}"], euler_B, atol=1e-12)


def test_small_sampling_period_is_more_accurate() -> None:
    data = load_npz(DATA_DIR)
    error_small = data["y_exact_0p1"] - data["y_euler_0p1"]
    error_large = data["y_exact_0p5"] - data["y_euler_0p5"]
    assert np.sqrt(np.mean(error_small**2)) < np.sqrt(
        np.mean(error_large**2)
    )


def test_all_trajectories_are_finite() -> None:
    data = load_npz(DATA_DIR)
    for key, value in data.items():
        if key.startswith(("x_", "y_")):
            assert np.all(np.isfinite(value))


if __name__ == "__main__":
    test_stored_discrete_matrices_follow_theory()
    test_small_sampling_period_is_more_accurate()
    test_all_trajectories_are_finite()
    print("Simulation 02 tests passed.")
