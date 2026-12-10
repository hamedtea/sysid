#!/usr/bin/env python3
"""Verification tests for Chapter 2, Simulation 05."""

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
    / "filtered-white-noise"
)
sys.path.insert(0, str(DATA_GENERATOR_DIR))

from generate_data import generate_dataset
from run_experiment import analyze, load_dataset, theoretical_spectrum


class FilteredWhiteNoiseTests(unittest.TestCase):
    def test_theoretical_spectrum_matches_the_filter(self) -> None:
        omega = np.array([0.0, np.pi])
        expected = np.array(
            [
                0.25 / (1.0 - 0.7) ** 2,
                0.25 / (1.0 + 0.7) ** 2,
            ]
        )
        actual = theoretical_spectrum(omega, 0.25, 0.7)
        np.testing.assert_allclose(actual, expected, atol=1e-14)

    def test_filtered_record_has_the_expected_variance_scale(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            data_dir = Path(temporary_directory)
            generate_dataset(data_dir)
            data = load_dataset(data_dir)
            results = analyze(data)

        theoretical_variance = (
            results["variance"]["filtered_noise_theoretical"]
        )
        sample_variance = results["variance"]["filtered_noise_sample"]
        self.assertLess(abs(sample_variance - theoretical_variance), 0.08)
        self.assertLess(
            results["verification"][
                "raw_periodogram_parseval_relative_error"
            ],
            1e-13,
        )

    def test_generation_is_reproducible_with_the_same_seed(self) -> None:
        with (
            tempfile.TemporaryDirectory() as first_directory,
            tempfile.TemporaryDirectory() as second_directory,
        ):
            first = Path(first_directory)
            second = Path(second_directory)
            generate_dataset(first)
            generate_dataset(second)
            first_data = load_dataset(first)
            second_data = load_dataset(second)

        np.testing.assert_array_equal(first_data["e"], second_data["e"])
        np.testing.assert_array_equal(first_data["v"], second_data["v"])


if __name__ == "__main__":
    unittest.main()
