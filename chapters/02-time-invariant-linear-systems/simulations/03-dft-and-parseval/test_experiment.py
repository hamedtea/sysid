#!/usr/bin/env python3
"""Verification tests for Chapter 2, Simulation 03."""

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
    / "dft-and-parseval"
)
sys.path.insert(0, str(DATA_GENERATOR_DIR))

from generate_data import generate_dataset
from run_experiment import (
    analyze,
    finite_fourier_transform,
    inverse_dft,
    load_dataset,
)


class DftAndParsevalTests(unittest.TestCase):
    def test_inverse_dft_reconstructs_a_record(self) -> None:
        record = np.array([1.0, -2.0, 0.5, 3.0])
        coefficients = finite_fourier_transform(record)
        reconstruction = inverse_dft(coefficients)
        np.testing.assert_allclose(reconstruction.real, record, atol=1e-14)

    def test_generated_record_satisfies_parseval(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            data_dir = Path(temporary_directory)
            generate_dataset(data_dir)
            results = analyze(load_dataset(data_dir))

        verification = results["verification"]
        self.assertLess(verification["relative_parseval_error"], 1e-13)
        self.assertLess(verification["max_inverse_dft_error"], 1e-13)

    def test_expected_dft_bins_are_dominant(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            data_dir = Path(temporary_directory)
            generate_dataset(data_dir)
            data = load_dataset(data_dir)

        coefficients = finite_fourier_transform(data["u"])
        magnitudes = np.abs(coefficients)
        positive = magnitudes[: len(magnitudes) // 2]
        dominant_bins = set(np.argsort(positive)[-3:])
        self.assertEqual(dominant_bins, {17, 61, 89})


if __name__ == "__main__":
    unittest.main()
