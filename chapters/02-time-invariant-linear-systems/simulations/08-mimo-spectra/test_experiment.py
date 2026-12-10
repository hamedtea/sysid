#!/usr/bin/env python3
"""Verification tests for Chapter 2, Simulation 08."""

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
    / "mimo-spectra"
)
sys.path.insert(0, str(DATA_GENERATOR_DIR))

from generate_data import generate_dataset
from run_experiment import (
    analyze,
    load_dataset,
    theoretical_output_spectrum,
    transfer_matrices,
)


class MimoSpectraTests(unittest.TestCase):
    def test_transfer_matrices_have_two_by_two_dimensions(self) -> None:
        omega = np.linspace(0.0, np.pi, 16)
        g, h = transfer_matrices(omega)
        self.assertEqual(g.shape, (16, 2, 2))
        self.assertEqual(h.shape, (16, 2, 2))

    def test_theoretical_spectrum_is_hermitian_positive(self) -> None:
        omega = np.linspace(0.0, np.pi, 16)
        lambda_u = np.array([[1.0, 0.2], [0.2, 0.7]])
        lambda_e = np.array([[0.25, 0.05], [0.05, 0.16]])
        spectrum = theoretical_output_spectrum(
            omega, lambda_u, lambda_e
        )
        for matrix in spectrum:
            np.testing.assert_allclose(matrix, matrix.conj().T)
            self.assertGreaterEqual(
                np.min(np.linalg.eigvalsh(matrix)), -1e-12
            )

    def test_empirical_matrix_spectra_are_finite(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            data_dir = Path(temporary_directory)
            generate_dataset(data_dir)
            results = analyze(load_dataset(data_dir))

        self.assertTrue(np.isfinite(
            results["verification"]["diagonal_relative_rmse"]
        ))
        self.assertTrue(np.isfinite(
            results["verification"]["cross_spectrum_relative_rmse"]
        ))


if __name__ == "__main__":
    unittest.main()
