"""Shared numerical helpers for the Chapter 4 experiments.

The helpers keep the five experiments independent while using the same
conventions as Ljung (1999): polynomials are written in powers of
``q^{-1}``, transfer functions are causal, and all records are generated with
documented random seeds.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import numpy as np


REPOSITORY_ROOT = Path(__file__).resolve().parents[3]


def save_json(path: Path, payload: dict[str, Any]) -> None:
    """Write a consistently formatted JSON result or metadata file."""

    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")


def load_npz(data_dir: Path) -> dict[str, np.ndarray]:
    """Load every array from a Chapter 4 ``data.npz`` archive."""

    with np.load(data_dir / "data.npz", allow_pickle=False) as archive:
        return {key: archive[key] for key in archive.files}


def repository_reference(path: Path) -> str:
    """Return a portable path relative to the repository root."""

    try:
        return path.resolve().relative_to(REPOSITORY_ROOT).as_posix()
    except ValueError:
        return path.resolve().as_posix()


def generate_input(k: np.ndarray, rng: np.random.Generator) -> np.ndarray:
    """Generate a reproducible broadband input for scalar experiments."""

    block_length = 8
    n_blocks = int(np.ceil(len(k) / block_length))
    bits = rng.choice(np.array([-1.0, 1.0]), size=n_blocks)
    prbs = np.repeat(bits, block_length)[: len(k)]
    return (
        0.55 * np.sin(0.071 * k)
        + 0.30 * np.cos(0.191 * k + 0.4)
        + 0.35 * prbs
    )


def polynomial_difference(first: np.ndarray, second: np.ndarray) -> np.ndarray:
    """Return ``first - second`` after zero-padding the shorter polynomial."""

    first = np.asarray(first, dtype=float)
    second = np.asarray(second, dtype=float)
    length = max(len(first), len(second))
    result = np.zeros(length, dtype=float)
    result[: len(first)] += first
    result[: len(second)] -= second
    return result


def filter_rational(
    signal: np.ndarray,
    numerator: np.ndarray,
    denominator: np.ndarray,
) -> np.ndarray:
    """Apply ``numerator(q^-1)/denominator(q^-1)`` causally.

    The first coefficient of each polynomial is the zero-delay coefficient.
    Values before the beginning of the supplied record are initialized to
    zero; experiment generators use burn-in when that transient matters.
    """

    signal = np.asarray(signal, dtype=float)
    numerator = np.asarray(numerator, dtype=float)
    denominator = np.asarray(denominator, dtype=float)
    if denominator[0] == 0.0:
        raise ValueError("denominator zero-delay coefficient must be nonzero")

    output = np.zeros_like(signal, dtype=float)
    for index in range(len(signal)):
        feedforward = 0.0
        for lag, coefficient in enumerate(numerator):
            if index >= lag:
                feedforward += coefficient * signal[index - lag]
        feedback = 0.0
        for lag, coefficient in enumerate(denominator[1:], start=1):
            if index >= lag:
                feedback += coefficient * output[index - lag]
        output[index] = (feedforward - feedback) / denominator[0]
    return output


def rational_frequency_response(
    numerator: np.ndarray,
    denominator: np.ndarray,
    omega: np.ndarray,
) -> np.ndarray:
    """Evaluate a causal rational transfer function on the unit circle."""

    delay = np.exp(-1j * np.asarray(omega, dtype=float))
    numerator_value = sum(
        coefficient * delay**lag
        for lag, coefficient in enumerate(np.asarray(numerator, dtype=float))
    )
    denominator_value = sum(
        coefficient * delay**lag
        for lag, coefficient in enumerate(np.asarray(denominator, dtype=float))
    )
    return numerator_value / denominator_value


def general_predictor(
    input_signal: np.ndarray,
    measured_output: np.ndarray,
    A: np.ndarray,
    B: np.ndarray,
    C: np.ndarray,
    D: np.ndarray,
    F: np.ndarray,
) -> np.ndarray:
    """Evaluate the predictor of Ljung's general family (4.33)--(4.45).

    With

    ``G = B/(A F)`` and ``H = C/(A D)``,

    the predictor filters are ``W_u = D B/(C F)`` and
    ``W_y = 1 - A D/C``.
    """

    wu_numerator = np.convolve(D, B)
    wu_denominator = np.convolve(C, F)
    wy_numerator = polynomial_difference(C, np.convolve(A, D))
    prediction_from_input = filter_rational(
        input_signal, wu_numerator, wu_denominator
    )
    prediction_from_output = filter_rational(
        measured_output, wy_numerator, C
    )
    return prediction_from_input + prediction_from_output


def matrix_exponential(matrix: np.ndarray) -> np.ndarray:
    """Compute a small matrix exponential using an eigendecomposition."""

    matrix = np.asarray(matrix, dtype=float)
    eigenvalues, eigenvectors = np.linalg.eig(matrix)
    exponential = eigenvectors @ np.diag(np.exp(eigenvalues)) @ np.linalg.inv(
        eigenvectors
    )
    return np.real_if_close(exponential, tol=1000).real


def exact_zero_order_hold(
    F: np.ndarray,
    G: np.ndarray,
    sample_period: float,
) -> tuple[np.ndarray, np.ndarray]:
    """Return exact ``A_d`` and ``B_d`` for piecewise-constant input."""

    F = np.asarray(F, dtype=float)
    G = np.asarray(G, dtype=float)
    n_states, n_inputs = G.shape
    augmented = np.zeros((n_states + n_inputs, n_states + n_inputs))
    augmented[:n_states, :n_states] = F
    augmented[:n_states, n_states:] = G
    exponential = matrix_exponential(augmented * sample_period)
    return (
        exponential[:n_states, :n_states],
        exponential[:n_states, n_states:],
    )


def euler_discretization(
    F: np.ndarray,
    G: np.ndarray,
    sample_period: float,
) -> tuple[np.ndarray, np.ndarray]:
    """Return the forward-Euler discrete-time approximation."""

    identity = np.eye(F.shape[0])
    return identity + sample_period * F, sample_period * G


def simulate_state_space(
    A: np.ndarray,
    B: np.ndarray,
    C: np.ndarray,
    input_signal: np.ndarray,
    D: np.ndarray | None = None,
    initial_state: np.ndarray | None = None,
) -> tuple[np.ndarray, np.ndarray]:
    """Simulate a discrete-time state-space model."""

    A = np.asarray(A, dtype=float)
    B = np.asarray(B, dtype=float)
    C = np.asarray(C, dtype=float)
    input_signal = np.asarray(input_signal, dtype=float)
    n_samples = len(input_signal)
    n_states = A.shape[0]
    n_outputs = C.shape[0]
    state = np.zeros(n_states) if initial_state is None else initial_state.copy()
    direct = np.zeros((n_outputs, B.shape[1])) if D is None else np.asarray(D)
    states = np.zeros((n_samples, n_states))
    outputs = np.zeros((n_samples, n_outputs))
    for index in range(n_samples):
        states[index] = state
        outputs[index] = C @ state + direct @ np.atleast_1d(input_signal[index])
        state = A @ state + B @ np.atleast_1d(input_signal[index])
    return states, outputs


def solve_steady_state_kalman(
    A: np.ndarray,
    C: np.ndarray,
    Q: np.ndarray,
    R: np.ndarray,
    cross_covariance: np.ndarray | None = None,
    tolerance: float = 1e-12,
    maximum_iterations: int = 10000,
) -> tuple[np.ndarray, np.ndarray, int]:
    """Solve the stationary Riccati equation and return ``P`` and ``K``."""

    A = np.asarray(A, dtype=float)
    C = np.asarray(C, dtype=float)
    Q = np.asarray(Q, dtype=float)
    R = np.asarray(R, dtype=float)
    cross = np.zeros((A.shape[0], C.shape[0]))
    if cross_covariance is not None:
        cross = np.asarray(cross_covariance, dtype=float)
    P = Q.copy()
    for iteration in range(1, maximum_iterations + 1):
        innovation_covariance = C @ P @ C.T + R
        gain_numerator = A @ P @ C.T + cross
        gain = gain_numerator @ np.linalg.inv(innovation_covariance)
        next_P = (
            A @ P @ A.T
            + Q
            - gain @ innovation_covariance @ gain.T
        )
        next_P = 0.5 * (next_P + next_P.T)
        if np.max(np.abs(next_P - P)) < tolerance:
            P = next_P
            break
        P = next_P
    else:
        raise RuntimeError("stationary Riccati iteration did not converge")
    innovation_covariance = C @ P @ C.T + R
    gain = (A @ P @ C.T + cross) @ np.linalg.inv(innovation_covariance)
    return P, gain, iteration


def run_kalman_predictor(
    A: np.ndarray,
    B: np.ndarray,
    C: np.ndarray,
    Q: np.ndarray,
    R: np.ndarray,
    input_signal: np.ndarray,
    measured_output: np.ndarray,
    initial_covariance: np.ndarray,
    steady_state_gain: np.ndarray | None = None,
    cross_covariance: np.ndarray | None = None,
) -> dict[str, np.ndarray]:
    """Run either the time-varying or steady-state innovations predictor."""

    A = np.asarray(A, dtype=float)
    B = np.asarray(B, dtype=float)
    C = np.asarray(C, dtype=float)
    Q = np.asarray(Q, dtype=float)
    R = np.asarray(R, dtype=float)
    input_signal = np.asarray(input_signal, dtype=float)
    measured_output = np.asarray(measured_output, dtype=float)
    cross = np.zeros((A.shape[0], C.shape[0]))
    if cross_covariance is not None:
        cross = np.asarray(cross_covariance, dtype=float)
    n_samples = len(input_signal)
    n_states = A.shape[0]
    n_outputs = C.shape[0]
    estimate = np.zeros(n_states)
    covariance = np.asarray(initial_covariance, dtype=float).copy()
    state_predictions = np.zeros((n_samples, n_states))
    output_predictions = np.zeros((n_samples, n_outputs))
    innovations = np.zeros((n_samples, n_outputs))
    gains = np.zeros((n_samples, n_states, n_outputs))
    covariances = np.zeros((n_samples, n_states, n_states))
    for index in range(n_samples):
        state_predictions[index] = estimate
        output_predictions[index] = C @ estimate
        innovations[index] = measured_output[index] - output_predictions[index]
        if steady_state_gain is None:
            innovation_covariance = C @ covariance @ C.T + R
            gain = (A @ covariance @ C.T + cross) @ np.linalg.inv(
                innovation_covariance
            )
        else:
            gain = np.asarray(steady_state_gain, dtype=float)
        gains[index] = gain
        covariances[index] = covariance
        estimate = (
            A @ estimate
            + B @ np.atleast_1d(input_signal[index])
            + gain @ innovations[index]
        )
        if steady_state_gain is None:
            covariance = (
                A @ covariance @ A.T
                + Q
                - gain @ innovation_covariance @ gain.T
            )
            covariance = 0.5 * (covariance + covariance.T)
    return {
        "state_prediction": state_predictions,
        "output_prediction": output_predictions,
        "innovation": innovations,
        "gain": gains,
        "covariance": covariances,
    }


def autocorrelation(signal: np.ndarray, maximum_lag: int) -> np.ndarray:
    """Return normalized autocorrelation for lags ``0..maximum_lag``."""

    centered = np.asarray(signal, dtype=float) - np.mean(signal)
    denominator = float(np.dot(centered, centered))
    if denominator == 0.0:
        return np.zeros(maximum_lag + 1)
    return np.array(
        [np.dot(centered[: len(centered) - lag], centered[lag:]) / denominator
         for lag in range(maximum_lag + 1)]
    )


def controllability_matrix(A: np.ndarray, B: np.ndarray) -> np.ndarray:
    """Construct the finite controllability matrix."""

    n_states = A.shape[0]
    return np.column_stack([np.linalg.matrix_power(A, lag) @ B for lag in range(n_states)])


def observability_matrix(A: np.ndarray, C: np.ndarray) -> np.ndarray:
    """Construct the finite observability matrix."""

    n_states = A.shape[0]
    return np.vstack([C @ np.linalg.matrix_power(A, lag) for lag in range(n_states)])


def block_hankel(blocks: list[np.ndarray], rows: int, columns: int) -> np.ndarray:
    """Construct a block Hankel matrix from sequential Markov blocks."""

    if len(blocks) < rows + columns - 1:
        raise ValueError("not enough blocks for the requested Hankel matrix")
    return np.block(
        [
            [blocks[row + column] for column in range(columns)]
            for row in range(rows)
        ]
    )
