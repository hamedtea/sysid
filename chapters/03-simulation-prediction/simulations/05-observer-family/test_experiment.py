#!/usr/bin/env python3
"""Checks for Chapter 3 Simulation 05."""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np


COMMON_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(COMMON_DIR))
from common import (  # noqa: E402
    convolution_observer,
    load_npz,
    observer_family_prediction,
    recursive_observer,
)


DATA_DIR = (
    Path(__file__).resolve().parents[4]
    / "datasets"
    / "ch03"
    / "synthetic"
    / "observer-family"
)


def test_observers_have_expected_shapes() -> None:
    data = load_npz(DATA_DIR)
    assert data["y_convolution"].shape == data["y_clean"].shape
    assert data["y_recursive"].shape == data["y_clean"].shape
    assert data["y_w_family"].shape == (
        len(data["rho_values"]), len(data["y_clean"])
    )


def test_convolution_and_recursive_implementations() -> None:
    data = load_npz(DATA_DIR)
    gain = float(data["g_gain"].item())
    pole = float(data["g_pole"].item())
    np.testing.assert_allclose(
        data["y_convolution"],
        convolution_observer(data["u"], gain, pole),
    )
    np.testing.assert_allclose(
        data["y_recursive"],
        recursive_observer(data["u"], data["y_measured"], gain, pole),
    )


def test_observer_family_filters_measurement_error() -> None:
    data = load_npz(DATA_DIR)
    clean = data["y_clean"]
    measured = data["y_measured"]
    disturbance = data["v"]
    for rho, stored in zip(data["rho_values"], data["y_w_family"]):
        prediction = observer_family_prediction(
            clean, measured, float(rho)
        )
        expected_error = disturbance - float(rho) * np.r_[0.0, disturbance[:-1]]
        np.testing.assert_allclose(prediction, stored, atol=1e-12)
        np.testing.assert_allclose(
            measured - prediction, expected_error, atol=1e-12
        )


if __name__ == "__main__":
    test_observers_have_expected_shapes()
    test_convolution_and_recursive_implementations()
    test_observer_family_filters_measurement_error()
    print("Simulation 05 tests passed.")
