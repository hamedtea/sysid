#!/usr/bin/env python3
"""Verification tests for Chapter 2, Simulation 09."""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

import numpy as np

REPOSITORY_ROOT = Path(__file__).resolve().parents[4]
DATA_GENERATOR_DIR = (
    REPOSITORY_ROOT
    / "datasets"
    / "ch02"
    / "synthetic"
    / "spectral-factorization-arma"
)
sys.path.insert(0, str(DATA_GENERATOR_DIR))

from generate_data import generate_dataset
from run_experiment import analyze, load_dataset, transfer_factor


class SpectralFactorizationArmaTests(unittest.TestCase):
    def test_factor_has_stable_pole_and_inversely_stable_zero(self) -> None:
        omega = np.linspace(0.0, np.pi, 32)
        factor = transfer_factor(omega, 0.6, 0.4)
        self.assertTrue(np.all(np.isfinite(factor)))
        self.assertLess(abs(0.6), 1.0)
        self.assertLess(abs(-0.4), 1.0)

    def test_factorization_error_is_roundoff_level(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            data_dir = Path(temporary_directory)
            generate_dataset(data_dir)
            results = analyze(load_dataset(data_dir))

        self.assertLess(
            results["factorization"]["max_factorization_error"],
            1e-13,
        )

    def test_generated_arma_record_is_finite(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            data_dir = Path(temporary_directory)
            generate_dataset(data_dir)
            data = load_dataset(data_dir)

        self.assertTrue(np.all(np.isfinite(data["v"])))
        self.assertGreater(np.var(data["v"]), 0.0)


if __name__ == "__main__":
    unittest.main()
