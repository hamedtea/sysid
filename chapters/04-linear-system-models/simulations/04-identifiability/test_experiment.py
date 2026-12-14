#!/usr/bin/env python3
"""Tests for Chapter 4 Simulation 04."""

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
    gram_matrix,
    oe_response,
    predictor_gradient,
)


DATA_DIR = (
    Path(__file__).resolve().parents[4]
    / "datasets"
    / "ch04"
    / "synthetic"
    / "identifiability"
)


def test_common_factor_preserves_transfer_function() -> None:
    data = load_npz(DATA_DIR)
    base = oe_response(data["theta_base"], data["omega"])
    common = oe_response(data["theta_common"], data["omega"])
    np.testing.assert_allclose(base, common, atol=1e-10)


def test_gram_matrix_detects_rank_loss() -> None:
    data = load_npz(DATA_DIR)
    identifiable = gram_matrix(
        predictor_gradient(data["theta_identifiable"], data["omega"])
    )
    common = gram_matrix(
        predictor_gradient(data["theta_common"], data["omega"])
    )
    identifiable_eigenvalues = np.linalg.eigvalsh(identifiable)
    common_eigenvalues = np.linalg.eigvalsh(common)
    assert identifiable_eigenvalues[0] > 1e-6
    assert common_eigenvalues[0] < 1e-8


def test_gradients_are_finite() -> None:
    data = load_npz(DATA_DIR)
    for theta in (data["theta_identifiable"], data["theta_common"]):
        gradient = predictor_gradient(theta, data["omega"])
        assert np.all(np.isfinite(gradient))


if __name__ == "__main__":
    test_common_factor_preserves_transfer_function()
    test_gram_matrix_detects_rank_loss()
    test_gradients_are_finite()
    print("Simulation 04 tests passed.")
