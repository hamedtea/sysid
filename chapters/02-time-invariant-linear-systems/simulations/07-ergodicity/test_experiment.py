#!/usr/bin/env python3
"""Verification tests for Chapter 2, Simulation 07."""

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
    / "ergodicity"
)
sys.path.insert(0, str(DATA_GENERATOR_DIR))

from generate_data import generate_dataset
from run_experiment import analyze, load_dataset, sample_covariance


class ErgodicityTests(unittest.TestCase):
    def test_covariance_function_has_the_expected_zero_lag(self) -> None:
        signal = np.arange(1.0, 6.0)
        covariance = sample_covariance(signal, 2)
        self.assertAlmostEqual(covariance[0], np.mean(signal**2))

    def test_long_prefix_approaches_the_ensemble_properties(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            data_dir = Path(temporary_directory)
            generate_dataset(data_dir)
            results = analyze(load_dataset(data_dir))

        verification = results["verification"]
        self.assertLess(verification["final_absolute_mean"], 0.1)
        self.assertLess(verification["final_covariance_rmse"], 0.1)

    def test_prefix_lengths_are_increasing(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            data_dir = Path(temporary_directory)
            generate_dataset(data_dir)
            data = load_dataset(data_dir)

        lengths = data["lengths"]
        self.assertTrue(np.all(np.diff(lengths) > 0))


if __name__ == "__main__":
    unittest.main()
