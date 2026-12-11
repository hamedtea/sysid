"""Shared numerical helpers for the Chapter 3 experiments.

The functions in this module implement the scalar model used throughout the
five experiments:

    G(q) = 0.8 q^(-1) / (1 - 0.6 q^(-1))
    H(q) = 1 / (1 - 0.7 q^(-1))

The model is deliberately the same type of stable, monic example used in the
Chapter 2 repository.  Keeping the data generation in one place makes the
prediction and observer comparisons reproducible.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import numpy as np


DEFAULT_CONFIG: dict[str, float | int] = {
    "n_samples": 4096,
    "sample_period": 1.0,
    "burn_in": 1000,
    "seed": 2026,
    "noise_variance": 0.25,
    "g_gain": 0.8,
    "g_pole": 0.6,
    "h_pole": 0.7,
}

REPOSITORY_ROOT = Path(__file__).resolve().parents[3]


def make_config(
    parameters: dict[str, float | int] | None = None,
) -> dict[str, float | int]:
    """Return the default scalar-model configuration with overrides."""

    config = dict(DEFAULT_CONFIG)
    if parameters is not None:
        config.update(parameters)
    return config


def delayed(signal: np.ndarray) -> np.ndarray:
    """Return a one-sample delayed version with a zero initial value."""

    output = np.zeros_like(signal, dtype=float)
    output[1:] = signal[:-1]
    return output


def generate_input(k: np.ndarray, rng: np.random.Generator) -> np.ndarray:
    """Generate a reproducible broadband input for the model experiments."""

    block_length = 8
    n_blocks = int(np.ceil(len(k) / block_length))
    bits = rng.choice(np.array([-1.0, 1.0]), size=n_blocks)
    prbs = np.repeat(bits, block_length)[: len(k)]
    return (
        0.65 * np.sin(0.071 * k)
        + 0.35 * np.cos(0.191 * k + 0.4)
        + 0.30 * prbs
    )


def simulate_first_order(
    input_signal: np.ndarray,
    gain: float,
    pole: float,
    initial_state: float = 0.0,
) -> np.ndarray:
    """Simulate y(t)=pole*y(t-1)+gain*u(t-1)."""

    output = np.zeros(len(input_signal), dtype=float)
    previous = float(initial_state)
    for index, value in enumerate(input_signal):
        output[index] = pole * previous
        if index > 0:
            output[index] += gain * input_signal[index - 1]
        previous = output[index]
    return output


def filter_noise_ar1(
    innovation: np.ndarray,
    pole: float,
    zero: float = 0.0,
) -> np.ndarray:
    """Filter e with H(q)=(1-zero*q^-1)/(1-pole*q^-1)."""

    output = np.zeros(len(innovation), dtype=float)
    previous_innovation = 0.0
    previous_output = 0.0
    for index, value in enumerate(innovation):
        output[index] = (
            pole * previous_output
            + value
            - zero * previous_innovation
        )
        previous_innovation = value
        previous_output = output[index]
    return output


def inverse_filter_noise_ar1(
    disturbance: np.ndarray,
    pole: float,
    zero: float = 0.0,
) -> np.ndarray:
    """Apply H^{-1}(q)=(1-pole*q^-1)/(1-zero*q^-1) causally."""

    recovered = np.zeros(len(disturbance), dtype=float)
    previous_disturbance = 0.0
    previous_recovered = 0.0
    for index, value in enumerate(disturbance):
        recovered[index] = (
            zero * previous_recovered
            + value
            - pole * previous_disturbance
        )
        previous_disturbance = value
        previous_recovered = recovered[index]
    return recovered


def generate_scalar_record(
    parameters: dict[str, float | int] | None = None,
) -> dict[str, np.ndarray | float | int]:
    """Generate u, e, y_clean, v, and y for the Chapter 3 scalar model."""

    config = make_config(parameters)
    n_samples = int(config["n_samples"])
    burn_in = int(config["burn_in"])
    sample_period = float(config["sample_period"])
    seed = int(config["seed"])
    noise_variance = float(config["noise_variance"])
    g_gain = float(config["g_gain"])
    g_pole = float(config["g_pole"])
    h_pole = float(config["h_pole"])

    total_samples = n_samples + burn_in
    k_all = np.arange(-burn_in, n_samples, dtype=int)
    input_rng = np.random.default_rng(seed + 1)
    noise_rng = np.random.default_rng(seed)
    input_all = generate_input(k_all, input_rng)
    innovation_all = np.sqrt(noise_variance) * noise_rng.standard_normal(
        total_samples
    )
    clean_all = simulate_first_order(input_all, g_gain, g_pole)
    disturbance_all = filter_noise_ar1(innovation_all, h_pole)
    measured_all = clean_all + disturbance_all

    retained = slice(burn_in, None)
    k = k_all[retained]
    return {
        "k": k,
        "t": sample_period * k,
        "u": input_all[retained],
        "e": innovation_all[retained],
        "y_clean": clean_all[retained],
        "v": disturbance_all[retained],
        "y": measured_all[retained],
        "n_samples": n_samples,
        "sample_period": sample_period,
        "burn_in": burn_in,
        "seed": seed,
        "noise_variance": noise_variance,
        "g_gain": g_gain,
        "g_pole": g_pole,
        "h_pole": h_pole,
    }


def one_step_predictor(
    clean_output: np.ndarray,
    measured_output: np.ndarray,
    noise_pole: float,
) -> np.ndarray:
    """Evaluate Ljung's equation (3.20) for H(q)=1/(1-a*q^-1)."""

    prediction = np.zeros_like(measured_output, dtype=float)
    prediction[0] = clean_output[0]
    prediction[1:] = (
        clean_output[1:]
        - noise_pole * clean_output[:-1]
        + noise_pole * measured_output[:-1]
    )
    return prediction


def k_step_predictor(
    clean_output: np.ndarray,
    disturbance: np.ndarray,
    noise_pole: float,
    horizon: int,
) -> np.ndarray:
    """Return y_hat(t+h|t) for the AR(1) noise model."""

    if horizon < 1 or horizon >= len(clean_output):
        raise ValueError("horizon must satisfy 1 <= horizon < record length")
    return clean_output[horizon:] + noise_pole**horizon * disturbance[:-horizon]


def convolution_observer(
    input_signal: np.ndarray,
    gain: float,
    pole: float,
) -> np.ndarray:
    """Compute the finite-record convolution observer for G(q)."""

    impulse_response = gain * pole ** np.arange(len(input_signal))
    convolution = np.convolve(input_signal, impulse_response)
    estimate = np.zeros(len(input_signal), dtype=float)
    estimate[1:] = convolution[: len(input_signal) - 1]
    return estimate


def recursive_observer(
    input_signal: np.ndarray,
    measured_output: np.ndarray,
    gain: float,
    pole: float,
) -> np.ndarray:
    """Compute the recursive observer y_hat(t)=a*y(t-1)+b*u(t-1)."""

    estimate = np.zeros(len(input_signal), dtype=float)
    estimate[1:] = (
        pole * measured_output[:-1] + gain * input_signal[:-1]
    )
    return estimate


def observer_family_prediction(
    clean_output: np.ndarray,
    measured_output: np.ndarray,
    rho: float,
) -> np.ndarray:
    """Evaluate equation (3.42) for W(q)=1-rho*q^-1."""

    return (
        clean_output
        - rho * delayed(clean_output)
        + rho * delayed(measured_output)
    )


def save_json(path: Path, payload: dict[str, Any]) -> None:
    """Write a consistently formatted JSON result or metadata file."""

    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")


def repository_reference(path: Path) -> str:
    """Return a portable repository-relative path when possible."""

    try:
        return str(path.resolve().relative_to(REPOSITORY_ROOT))
    except ValueError:
        return str(path)


def scalar(data: dict[str, np.ndarray], name: str) -> float:
    """Read a scalar value stored in an NPZ archive."""

    return float(np.asarray(data[name]).item())


def load_npz(data_dir: Path) -> dict[str, np.ndarray]:
    """Load a Chapter 3 dataset from data.npz."""

    data_path = data_dir / "data.npz"
    if not data_path.exists():
        raise FileNotFoundError(
            f"{data_path} does not exist. Generate it first with "
            f"python {data_dir / 'generate_data.py'}"
        )
    with np.load(data_path, allow_pickle=False) as data:
        return {name: data[name] for name in data.files}
