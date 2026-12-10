#!/usr/bin/env python3
"""Verification tests for Simulation 01.

Run from this directory with:

    python test_experiment.py
"""

import unittest

import numpy as np

from run_experiment import (
    sampled_convolution_sum,
    sampled_convolution_vectorized,
    sampled_impulse_response,
    zoh_pulse_output,
)


class ImpulseResponseSamplingTests(unittest.TestCase):
    def test_interval_integrals_have_the_expected_closed_form(self) -> None:
        gain = 1.5
        time_constant = 2.0
        sample_period = 0.5
        n_samples = 8
        ell = np.arange(1, n_samples + 1, dtype=float)
        expected = gain * (
            np.exp(-(ell - 1.0) * sample_period / time_constant)
            - np.exp(-ell * sample_period / time_constant)
        )

        actual = sampled_impulse_response(
            sample_period, n_samples, gain, time_constant
        )

        np.testing.assert_allclose(actual, expected, rtol=0.0, atol=1e-14)

    def test_impulse_input_produces_a_one_sample_delayed_response(self) -> None:
        response = sampled_impulse_response(0.5, 10, 1.5, 2.0)
        impulse = np.zeros(10)
        impulse[0] = 1.0

        output = sampled_convolution_sum(impulse, response)

        np.testing.assert_allclose(output[0], 0.0, atol=1e-14)
        np.testing.assert_allclose(output[1:], response[:-1], atol=1e-14)

    def test_two_convolution_implementations_agree(self) -> None:
        response = sampled_impulse_response(0.5, 20, 1.5, 2.0)
        input_sequence = np.array(
            [1.0, 1.0, -0.5, 0.75, 0.25, 0.25, -1.0, 0.0]
        )

        direct = sampled_convolution_sum(input_sequence, response)
        vectorized = sampled_convolution_vectorized(input_sequence, response)

        np.testing.assert_allclose(direct, vectorized, atol=1e-14)

    def test_zoh_pulse_samples_equal_interval_integrals(self) -> None:
        sample_period = 0.5
        gain = 1.5
        time_constant = 2.0
        sample_time = np.arange(10, dtype=float) * sample_period
        response = sampled_impulse_response(
            sample_period, len(sample_time), gain, time_constant
        )
        expected = np.r_[0.0, response[:-1]]

        actual = zoh_pulse_output(
            sample_time, sample_period, gain, time_constant
        )

        np.testing.assert_allclose(actual, expected, atol=1e-14)


if __name__ == "__main__":
    unittest.main()
