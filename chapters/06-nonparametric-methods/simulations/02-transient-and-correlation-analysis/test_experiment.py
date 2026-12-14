#!/usr/bin/env python3
"""Tests for Chapter 6 Section 6.1 simulation."""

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
    correlation_impulse_estimate,
    difference_step_response,
    true_impulse_response,
)


DATA_DIR = (
    Path(__file__).resolve().parents[4]
    / "datasets"
    / "ch06"
    / "synthetic"
    / "transient-and-correlation-analysis"
)


def test_clean_transient_relations() -> None:
    data = load_npz(DATA_DIR)
    truth = true_impulse_response()
    np.testing.assert_allclose(data["pulse_clean"][: len(truth)], truth)
    np.testing.assert_allclose(
        difference_step_response(data["step_clean"])[: len(truth)], truth
    )


def test_correlation_estimate_is_finite() -> None:
    data = load_npz(DATA_DIR)
    estimate = correlation_impulse_estimate(data["white_input"], data["white_output"])
    assert estimate.shape == (41,)
    assert np.all(np.isfinite(estimate))


if __name__ == "__main__":
    test_clean_transient_relations()
    test_correlation_estimate_is_finite()
    print("Chapter 6 Section 6.1 tests passed.")

