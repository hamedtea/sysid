#!/usr/bin/env python3
"""Tests for Chapter 6 Section 6.3 simulation."""

from __future__ import annotations

import sys
from pathlib import Path


COMMON_DIR = Path(__file__).resolve().parents[1]
EXPERIMENT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(COMMON_DIR))
sys.path.insert(0, str(EXPERIMENT_DIR))

from common import load_npz  # noqa: E402
from run_experiment import analyze  # noqa: E402


DATA_DIR = (
    Path(__file__).resolve().parents[4]
    / "datasets"
    / "ch06"
    / "synthetic"
    / "etfe-periodic-and-stochastic-inputs"
)


def test_periodic_input_has_fewer_excited_bins() -> None:
    results = analyze(load_npz(DATA_DIR))
    diagnostics = results["diagnostics"]
    assert diagnostics["periodic_valid_bins"] < diagnostics["stochastic_valid_bins"]
    assert diagnostics["periodic_valid_bins"] > 0
    assert diagnostics["stochastic_valid_fraction"] > 0.99


if __name__ == "__main__":
    test_periodic_input_has_fewer_excited_bins()
    print("Chapter 6 Section 6.3 tests passed.")

