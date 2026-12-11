#!/usr/bin/env python3
"""Checks for Chapter 3 Simulation 03."""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np


COMMON_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(COMMON_DIR))
from common import load_npz, one_step_predictor  # noqa: E402


DATA_DIR = (
    Path(__file__).resolve().parents[4]
    / "datasets"
    / "ch03"
    / "synthetic"
    / "one-step-prediction"
)


def test_prediction_error_is_innovation() -> None:
    data = load_npz(DATA_DIR)
    prediction = one_step_predictor(
        data["y_clean"], data["y"], float(data["h_pole"].item())
    )
    np.testing.assert_allclose(
        data["y"][1:] - prediction[1:], data["e"][1:], atol=1e-12
    )


def test_future_output_does_not_change_previous_prediction() -> None:
    data = load_npz(DATA_DIR)
    original = one_step_predictor(
        data["y_clean"], data["y"], float(data["h_pole"].item())
    )
    modified_y = data["y"].copy()
    index = 300
    modified_y[index + 1] += 10.0
    modified = one_step_predictor(
        data["y_clean"], modified_y, float(data["h_pole"].item())
    )
    np.testing.assert_allclose(modified[: index + 1], original[: index + 1])


if __name__ == "__main__":
    test_prediction_error_is_innovation()
    test_future_output_does_not_change_previous_prediction()
    print("Simulation 03 tests passed.")
