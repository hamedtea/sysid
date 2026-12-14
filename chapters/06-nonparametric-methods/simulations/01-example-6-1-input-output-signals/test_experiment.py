#!/usr/bin/env python3
"""Tests for Chapter 6 Example 6.1."""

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
    parzen_lag_window,
    prbs_signal,
    simulate_example_6_1,
    smoothed_transfer_estimate,
    true_transfer_response,
)
from run_experiment import compute_etfe  # noqa: E402


DATA_DIR = (
    Path(__file__).resolve().parents[4]
    / "datasets"
    / "ch06"
    / "synthetic"
    / "example-6-1-input-output-signals"
)


def test_prbs_has_maximal_length_period() -> None:
    sequence = prbs_signal(254)
    assert np.array_equal(sequence[:127], sequence[127:])
    assert set(np.unique(sequence)) == {-1.0, 1.0}


def test_difference_equation_matches_manual_calculation() -> None:
    input_signal = np.array([1.0, -1.0, 1.0, 1.0])
    innovation = np.zeros(4)
    output = simulate_example_6_1(input_signal, innovation)
    expected = np.array(
        [0.0, 1.0, 1.55 - 1.0 + 0.5, 1.55 * 1.05 - 0.7 + 1.0 - 0.5]
    )
    np.testing.assert_allclose(output, expected)


def test_generated_record_and_frequency_estimates_are_finite() -> None:
    data = load_npz(DATA_DIR)
    assert data["u"].shape == (1000,)
    assert data["y"].shape == (1000,)
    assert data["e"].shape == (1000,)
    assert np.isclose(float(data["noise_variance"]), 1.0)

    etfe_data = compute_etfe(data["u"], data["y"])
    assert np.mean(etfe_data["valid"]) > 0.99
    truth = true_transfer_response(etfe_data["omega"])
    for gamma in (10, 50, 200):
        estimate = smoothed_transfer_estimate(
            data["u"], data["y"], etfe_data["omega"], gamma
        )
        assert np.all(np.isfinite(estimate))
        assert np.all(np.isfinite(truth))


def test_parzen_window_properties() -> None:
    lags = np.arange(-10, 11)
    window = parzen_lag_window(lags, 10)
    assert np.isclose(window[10], 1.0)
    assert np.isclose(window[0], 0.0)
    assert np.isclose(window[-1], 0.0)
    assert np.all(window >= 0.0)
    np.testing.assert_allclose(window, window[::-1])


if __name__ == "__main__":
    test_prbs_has_maximal_length_period()
    test_difference_equation_matches_manual_calculation()
    test_generated_record_and_frequency_estimates_are_finite()
    test_parzen_window_properties()
    print("Chapter 6 Example 6.1 tests passed.")

