#!/usr/bin/env python3
"""Checks for Chapter 3 Simulation 01."""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np


COMMON_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(COMMON_DIR))
from common import load_npz  # noqa: E402


DATA_DIR = (
    Path(__file__).resolve().parents[4]
    / "datasets"
    / "ch03"
    / "synthetic"
    / "model-simulation"
)


def test_output_decomposition() -> None:
    data = load_npz(DATA_DIR)
    np.testing.assert_allclose(
        data["y"], data["y_clean"] + data["v"], atol=1e-12
    )


def test_dataset_has_required_signals() -> None:
    data = load_npz(DATA_DIR)
    for name in ("u", "e", "y_clean", "v", "y"):
        assert name in data
        assert len(data[name]) == 4096


if __name__ == "__main__":
    test_output_decomposition()
    test_dataset_has_required_signals()
    print("Simulation 01 tests passed.")
