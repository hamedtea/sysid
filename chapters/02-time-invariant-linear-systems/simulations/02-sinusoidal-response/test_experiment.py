#!/usr/bin/env python3
"""Verification tests for Chapter 2, Simulation 02."""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path
import sys

import numpy as np

REPOSITORY_ROOT = Path(__file__).resolve().parents[4]
DATA_GENERATOR_DIR = (
    REPOSITORY_ROOT
    / "datasets"
    / "ch02"
    / "synthetic"
    / "sinusoidal-response"
)
sys.path.insert(0, str(DATA_GENERATOR_DIR))

from generate_data import generate_dataset
from run_experiment import analyze, frequency_response, load_dataset


class SinusoidalResponseTests(unittest.TestCase):
    def test_frequency_response_has_the_expected_value(self) -> None:
        omega = np.pi / 16.0
        expected = (
            0.8 * np.exp(-1j * omega)
            / (1.0 - 0.6 * np.exp(-1j * omega))
        )

        actual = frequency_response(omega, 0.8, 0.6)

        self.assertAlmostEqual(abs(actual - expected), 0.0, places=14)

    def test_generated_record_is_in_steady_state(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            data_dir = Path(temporary_directory)
            generate_dataset(data_dir)
            results = analyze(load_dataset(data_dir))

        verification = results["verification"]
        self.assertLess(verification["time_domain_rmse"], 1e-12)
        self.assertLess(verification["complex_transfer_error"], 1e-12)

    def test_dft_identifies_the_selected_frequency(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            data_dir = Path(temporary_directory)
            generate_dataset(data_dir)
            data = load_dataset(data_dir)

        input_dft = np.fft.fft(data["u"]) / np.sqrt(len(data["u"]))
        selected_bin = int(np.asarray(data["dft_bin"]).item())
        selected_magnitude = abs(input_dft[selected_bin])
        other_magnitudes = np.delete(
            abs(input_dft), [selected_bin, len(input_dft) - selected_bin]
        )

        self.assertGreater(selected_magnitude, 1.0)
        self.assertLess(np.max(other_magnitudes), 1e-10)


if __name__ == "__main__":
    unittest.main()
