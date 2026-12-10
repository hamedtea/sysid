#!/usr/bin/env python3
"""Verification tests for Chapter 2, Simulation 10."""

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
    / "mixed-deterministic-stochastic"
)
sys.path.insert(0, str(DATA_GENERATOR_DIR))

from generate_data import generate_dataset
from run_experiment import analyze, load_dataset


class MixedSignalTests(unittest.TestCase):
    def test_signal_is_the_sum_of_its_components(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            data_dir = Path(temporary_directory)
            generate_dataset(data_dir)
            data = load_dataset(data_dir)

        np.testing.assert_allclose(
            data["s"], data["u"] + data["v"], atol=1e-14
        )

    def test_deterministic_line_is_on_the_selected_bin(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            data_dir = Path(temporary_directory)
            generate_dataset(data_dir)
            data = load_dataset(data_dir)

        segment_length = len(data["s"]) // int(
            np.asarray(data["n_segments"]).item()
        )
        coefficients = np.fft.fft(data["u"][:segment_length])
        selected = int(
            np.asarray(data["deterministic_bin"]).item()
        ) // int(np.asarray(data["n_segments"]).item())
        self.assertGreater(abs(coefficients[selected]), 10.0)

    def test_additive_time_domain_error_is_zero(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            data_dir = Path(temporary_directory)
            generate_dataset(data_dir)
            results = analyze(load_dataset(data_dir))

        self.assertLess(
            results["verification"]["max_additive_time_domain_error"],
            1e-14,
        )


if __name__ == "__main__":
    unittest.main()
