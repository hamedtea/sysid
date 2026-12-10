#!/usr/bin/env python3
"""Verification tests for Chapter 2, Simulation 06."""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

REPOSITORY_ROOT = Path(__file__).resolve().parents[4]
DATA_GENERATOR_DIR = (
    REPOSITORY_ROOT
    / "datasets"
    / "ch02"
    / "synthetic"
    / "finite-record-filtering"
)
sys.path.insert(0, str(DATA_GENERATOR_DIR))

from generate_data import generate_dataset
from run_experiment import analyze, load_dataset


class FiniteRecordFilteringTests(unittest.TestCase):
    def test_observed_remainder_satisfies_theorem_bound(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            data_dir = Path(temporary_directory)
            generate_dataset(data_dir)
            results = analyze(load_dataset(data_dir))

        theorem = results["theorem_bound"]
        verification = results["verification"]
        self.assertTrue(verification["remainder_below_bound"])
        self.assertLessEqual(theorem["bound_ratio"], 1.0 + 1e-12)

    def test_finite_record_has_a_boundary_difference(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            data_dir = Path(temporary_directory)
            generate_dataset(data_dir)
            results = analyze(load_dataset(data_dir))

        difference = results["verification"][
            "max_time_domain_boundary_difference"
        ]
        self.assertGreater(difference, 0.0)


if __name__ == "__main__":
    unittest.main()
