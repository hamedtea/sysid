"""Shared helpers for the Chapter 6 nonparametric-method experiment."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import numpy as np


REPOSITORY_ROOT = Path(__file__).resolve().parents[3]


def save_json(path: Path, payload: dict[str, Any]) -> None:
    """Write a consistently formatted JSON file."""

    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")


def load_npz(data_dir: Path) -> dict[str, np.ndarray]:
    """Load every array from a Chapter 6 ``data.npz`` archive."""

    with np.load(data_dir / "data.npz", allow_pickle=False) as archive:
        return {key: archive[key] for key in archive.files}


def repository_reference(path: Path) -> str:
    """Return a portable path relative to the repository root."""

    try:
        return path.resolve().relative_to(REPOSITORY_ROOT).as_posix()
    except ValueError:
        return path.resolve().as_posix()


def prbs_signal(n_samples: int, initial_state: int = 0x7F) -> np.ndarray:
    """Generate a reproducible maximal-length binary sequence.

    The seven-bit recurrence uses the primitive polynomial ``x^7+x^6+1``.
    The register has period 127 for every nonzero initial state.  The binary
    levels are mapped to ``-1`` and ``+1`` so the signal is suitable as a
    broadband input for Example 6.1.
    """

    if n_samples < 1:
        raise ValueError("n_samples must be positive")
    if not 0 < initial_state < 2**7:
        raise ValueError("initial_state must be a nonzero seven-bit integer")

    state = int(initial_state)
    signal = np.empty(n_samples, dtype=float)
    for index in range(n_samples):
        signal[index] = 1.0 if (state & 1) else -1.0
        feedback = ((state >> 6) ^ (state >> 5)) & 1
        state = ((state << 1) & 0x7F) | feedback
    return signal


def simulate_example_6_1(
    input_signal: np.ndarray,
    innovation: np.ndarray,
) -> np.ndarray:
    """Simulate Ljung's equation (6.67) with zero pre-record history."""

    input_signal = np.asarray(input_signal, dtype=float)
    innovation = np.asarray(innovation, dtype=float)
    if input_signal.shape != innovation.shape:
        raise ValueError("input_signal and innovation must have the same shape")

    output = np.zeros_like(input_signal)
    for index in range(len(input_signal)):
        delayed_output = 0.0
        if index >= 1:
            delayed_output += 1.55 * output[index - 1]
        if index >= 2:
            delayed_output -= 0.70 * output[index - 2]

        delayed_input = 0.0
        if index >= 1:
            delayed_input += input_signal[index - 1]
        if index >= 2:
            delayed_input += 0.50 * input_signal[index - 2]

        output[index] = delayed_output + delayed_input + innovation[index]
    return output


def true_transfer_response(omega: np.ndarray) -> np.ndarray:
    """Evaluate the noise-free transfer function in Example 6.1."""

    delay = np.exp(-1j * np.asarray(omega, dtype=float))
    numerator = delay + 0.5 * delay**2
    denominator = 1.0 - 1.55 * delay + 0.70 * delay**2
    return numerator / denominator


def normalized_dft(signal: np.ndarray) -> np.ndarray:
    """Return the finite Fourier transform convention used in Chapter 6."""

    signal = np.asarray(signal, dtype=float)
    return np.fft.fft(signal) / np.sqrt(len(signal))


def positive_frequency_slice(n_samples: int) -> np.ndarray:
    """Return nonzero positive DFT-bin indices below the Nyquist bin."""

    return np.arange(1, n_samples // 2, dtype=int)


def lag_window(
    lags: np.ndarray,
    gamma: int,
    window: str = "parzen",
) -> np.ndarray:
    """Return a Table 6.1 lag window with support ``[-gamma, gamma]``."""

    if gamma < 1:
        raise ValueError("gamma must be positive")
    normalized_lag = np.abs(np.asarray(lags, dtype=float)) / float(gamma)
    name = window.lower()
    values = np.zeros_like(normalized_lag)
    supported = normalized_lag <= 1.0

    if name == "bartlett":
        values[supported] = 1.0 - normalized_lag[supported]
    elif name == "parzen":
        first = normalized_lag <= 0.5
        second = (normalized_lag > 0.5) & supported
        values[first] = (
            1.0
            - 6.0 * normalized_lag[first] ** 2
            + 6.0 * normalized_lag[first] ** 3
        )
        values[second] = 2.0 * (1.0 - normalized_lag[second]) ** 3
    elif name == "hamming":
        values[supported] = 0.54 + 0.46 * np.cos(
            np.pi * normalized_lag[supported]
        )
    else:
        raise ValueError("window must be Bartlett, Parzen, or Hamming")
    return values


def parzen_lag_window(lags: np.ndarray, gamma: int) -> np.ndarray:
    """Return Ljung's Parzen lag window with support ``[-gamma, gamma]``."""

    return lag_window(lags, gamma, window="parzen")


def smoothed_transfer_estimate(
    input_signal: np.ndarray,
    output_signal: np.ndarray,
    omega: np.ndarray,
    gamma: int,
    window: str = "parzen",
) -> np.ndarray:
    """Compute a window-smoothed ETFE using equations (6.46) and (6.55).

    The frequency-domain ratio in (6.46) is evaluated through the equivalent
    lag-window representation in (6.55).  The numerator is the smoothed
    output-input cross-spectrum and the denominator is the smoothed input
    spectrum.
    """

    input_signal = np.asarray(input_signal, dtype=float)
    output_signal = np.asarray(output_signal, dtype=float)
    if input_signal.shape != output_signal.shape:
        raise ValueError("input_signal and output_signal must have the same shape")

    n_samples = len(input_signal)
    lags = np.arange(-gamma, gamma + 1, dtype=int)
    lag_weights = lag_window(lags, gamma, window=window)
    input_dft = normalized_dft(input_signal)
    output_dft = normalized_dft(output_signal)
    cross_correlation = np.fft.ifft(output_dft * np.conj(input_dft))
    input_correlation = np.fft.ifft(np.abs(input_dft) ** 2)

    lag_indices = np.mod(lags, n_samples)
    weighted_cross = lag_weights * cross_correlation[lag_indices]
    weighted_input = lag_weights * input_correlation[lag_indices]
    exponential = np.exp(-1j * np.outer(np.asarray(omega, dtype=float), lags))
    numerator = exponential @ weighted_cross
    denominator = exponential @ weighted_input
    safe_denominator = np.where(
        np.abs(denominator) > 1e-12,
        denominator,
        np.nan + 0j,
    )
    return numerator / safe_denominator


def smoothed_spectrum(
    signal: np.ndarray,
    omega: np.ndarray,
    gamma: int,
    window: str = "parzen",
) -> np.ndarray:
    """Estimate an auto-spectrum with a lag window."""

    signal = np.asarray(signal, dtype=float)
    n_samples = len(signal)
    lags = np.arange(-gamma, gamma + 1, dtype=int)
    weights = lag_window(lags, gamma, window=window)
    transform = normalized_dft(signal)
    correlation = np.fft.ifft(np.abs(transform) ** 2)
    lag_indices = np.mod(lags, n_samples)
    weighted_correlation = weights * correlation[lag_indices]
    exponential = np.exp(-1j * np.outer(np.asarray(omega, dtype=float), lags))
    return np.real(exponential @ weighted_correlation)


def smoothed_cross_spectrum(
    first_signal: np.ndarray,
    second_signal: np.ndarray,
    omega: np.ndarray,
    gamma: int,
    window: str = "parzen",
) -> np.ndarray:
    """Estimate the cross-spectrum of ``first_signal`` and ``second_signal``."""

    first_signal = np.asarray(first_signal, dtype=float)
    second_signal = np.asarray(second_signal, dtype=float)
    if first_signal.shape != second_signal.shape:
        raise ValueError("signals must have the same shape")
    n_samples = len(first_signal)
    lags = np.arange(-gamma, gamma + 1, dtype=int)
    weights = lag_window(lags, gamma, window=window)
    first_transform = normalized_dft(first_signal)
    second_transform = normalized_dft(second_signal)
    correlation = np.fft.ifft(first_transform * np.conj(second_transform))
    lag_indices = np.mod(lags, n_samples)
    weighted_correlation = weights * correlation[lag_indices]
    exponential = np.exp(-1j * np.outer(np.asarray(omega, dtype=float), lags))
    return exponential @ weighted_correlation

