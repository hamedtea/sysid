#!/usr/bin/env python3
"""Verification tests for Chapter 2, Simulation 04."""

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
    / "periodogram"
)
sys.path.insert(0, str(DATA_GENERATOR_DIR))

from generate_data import generate_dataset
from run_experiment import analyze, load_dataset, periodogram


class PeriodogramTests(unittest.TestCase):
    def test_periodogram_uses_the_book_normalization(self) -> None:
        signal = np.cos(2.0 * np.pi * 2.0 * np.arange(16) / 16.0)
        values = periodogram(signal)

        self.assertAlmostEqual(values[2], 4.0, places=12)
        self.assertAlmostEqual(values[-2], 4.0, places=12)

    def test_sinusoidal_periodogram_has_two_spectral_lines(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            data_dir = Path(temporary_directory)
            generate_dataset(data_dir)
            results = analyze(load_dataset(data_dir))

        sinusoid = results["sinusoid"]
        self.assertEqual(set(sinusoid["peak_bins"][:2]), {20, 492})
        self.assertLess(sinusoid["relative_peak_error"], 1e-12)

    def test_periodic_signal_has_no_off_harmonic_energy(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            data_dir = Path(temporary_directory)
            generate_dataset(data_dir)
            results = analyze(load_dataset(data_dir))

        periodic = results["periodic_signal"]
        verification = results["verification"]
        self.assertLess(periodic["off_harmonic_energy_ratio"], 1e-12)
        self.assertLess(
            verification["periodic_parseval_relative_error"], 1e-12
        )


if __name__ == "__main__":
    unittest.main()
