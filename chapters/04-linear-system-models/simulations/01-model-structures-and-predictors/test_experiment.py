#!/usr/bin/env python3
"""Tests for Chapter 4 Simulation 01."""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np


COMMON_DIR = Path(__file__).resolve().parents[1]
EXPERIMENT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(COMMON_DIR))
sys.path.insert(0, str(EXPERIMENT_DIR))

from common import filter_rational, general_predictor, load_npz  # noqa: E402
from run_experiment import EVALUATION_START, MODEL_STRUCTURES  # noqa: E402


DATA_DIR = (
    Path(__file__).resolve().parents[4]
    / "datasets"
    / "ch04"
    / "synthetic"
    / "model-structures-and-predictors"
)


def test_true_model_reproduces_clean_and_disturbance_signals() -> None:
    data = load_npz(DATA_DIR)
    y_clean = filter_rational(data["u"], data["B_true"], data["F_true"])
    disturbance = filter_rational(data["e"], data["C_true"], data["D_true"])
    np.testing.assert_allclose(
        y_clean[EVALUATION_START:],
        data["y_clean"][EVALUATION_START:],
        atol=1e-10,
    )
    np.testing.assert_allclose(
        disturbance[EVALUATION_START:],
        data["v"][EVALUATION_START:],
        atol=1e-10,
    )


def test_box_jenkins_predictor_recovers_innovation() -> None:
    data = load_npz(DATA_DIR)
    structure = MODEL_STRUCTURES["Box-Jenkins"]
    prediction = general_predictor(
        data["u"],
        data["y"],
        structure["A"],
        structure["B"],
        structure["C"],
        structure["D"],
        structure["F"],
    )
    error = data["y"] - prediction
    np.testing.assert_allclose(
        error[EVALUATION_START:],
        data["e"][EVALUATION_START:],
        atol=1e-10,
    )


def test_all_candidate_predictors_are_finite() -> None:
    data = load_npz(DATA_DIR)
    for structure in MODEL_STRUCTURES.values():
        prediction = general_predictor(
            data["u"],
            data["y"],
            structure["A"],
            structure["B"],
            structure["C"],
            structure["D"],
            structure["F"],
        )
        assert np.all(np.isfinite(prediction))


if __name__ == "__main__":
    test_true_model_reproduces_clean_and_disturbance_signals()
    test_box_jenkins_predictor_recovers_innovation()
    test_all_candidate_predictors_are_finite()
    print("Simulation 01 tests passed.")
