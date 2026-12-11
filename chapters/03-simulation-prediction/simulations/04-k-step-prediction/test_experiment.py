#!/usr/bin/env python3
"""Checks for Chapter 3 Simulation 04."""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np


COMMON_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(COMMON_DIR))
from common import k_step_predictor, load_npz  # noqa: E402


DATA_DIR = (
    Path(__file__).resolve().parents[4]
    / "datasets"
    / "ch03"
    / "synthetic"
    / "k-step-prediction"
)


def test_future_innovation_identity() -> None:
    data = load_npz(DATA_DIR)
    clean = data["y_clean"]
    disturbance = data["v"]
    measured = data["y"]
    pole = float(data["h_pole"].item())
    for horizon in (1, 2, 5, 10):
        prediction = k_step_predictor(
            clean, disturbance, pole, horizon
        )
        error = measured[horizon:] - prediction
        future_error = (
            disturbance[horizon:]
            - pole**horizon * disturbance[:-horizon]
        )
        np.testing.assert_allclose(error, future_error, atol=1e-12)


def test_theoretical_variance_is_increasing() -> None:
    pole = 0.7
    noise_variance = 0.25
    variances = [
        noise_variance * sum(pole ** (2 * j) for j in range(h))
        for h in (1, 2, 5, 10)
    ]
    assert all(variances[i] < variances[i + 1] for i in range(3))


if __name__ == "__main__":
    test_future_innovation_identity()
    test_theoretical_variance_is_increasing()
    print("Simulation 04 tests passed.")
