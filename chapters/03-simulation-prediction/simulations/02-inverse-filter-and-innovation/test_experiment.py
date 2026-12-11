#!/usr/bin/env python3
"""Checks for Chapter 3 Simulation 02."""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np


COMMON_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(COMMON_DIR))
from common import inverse_filter_noise_ar1, load_npz  # noqa: E402


DATA_DIR = (
    Path(__file__).resolve().parents[4]
    / "datasets"
    / "ch03"
    / "synthetic"
    / "inverse-filter-and-innovation"
)


def test_minimum_phase_inverse() -> None:
    data = load_npz(DATA_DIR)
    recovered = inverse_filter_noise_ar1(
        data["v_minimum_phase"],
        float(data["h_pole"].item()),
        zero=0.0,
    )
    np.testing.assert_allclose(recovered[1:], data["e"][1:], atol=1e-12)
    np.testing.assert_allclose(
        data["e_recovered_minimum_phase"], data["e"], atol=1e-12
    )


def test_inverse_filter_equations_are_consistent() -> None:
    data = load_npz(DATA_DIR)
    pole = float(data["h_pole"].item())
    zero = float(data["zero_nonminimum"].item())
    reconstructed_minimum = (
        pole * np.r_[0.0, data["v_minimum_phase"][:-1]]
        + data["e"]
    )
    np.testing.assert_allclose(
        data["v_minimum_phase"][1:],
        reconstructed_minimum[1:],
        atol=1e-12,
    )
    reconstructed_nonminimum = (
        pole * np.r_[0.0, data["v_nonminimum_phase"][:-1]]
        + data["e"]
        - zero * np.r_[0.0, data["e"][:-1]]
    )
    np.testing.assert_allclose(
        data["v_nonminimum_phase"][1:],
        reconstructed_nonminimum[1:],
        atol=1e-12,
    )


def test_nonminimum_phase_inverse_is_unstable() -> None:
    data = load_npz(DATA_DIR)
    recovered = np.asarray(data["e_recovered_nonminimum_phase"])
    assert abs(recovered[-1]) > 1e6 * max(abs(recovered[0]), 1e-12)


if __name__ == "__main__":
    test_minimum_phase_inverse()
    test_inverse_filter_equations_are_consistent()
    test_nonminimum_phase_inverse_is_unstable()
    print("Simulation 02 tests passed.")
