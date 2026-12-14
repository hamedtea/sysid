#!/usr/bin/env python3
"""Simulation 02: transient and correlation analysis from Section 6.1."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


REPOSITORY_ROOT = Path(__file__).resolve().parents[4]
COMMON_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(COMMON_DIR))

from common import (  # noqa: E402
    load_npz,
    repository_reference,
    save_json,
    simulate_example_6_1,
)


DEFAULT_DATA_DIR = (
    REPOSITORY_ROOT
    / "datasets"
    / "ch06"
    / "synthetic"
    / "transient-and-correlation-analysis"
)
DEFAULT_OUTPUT_DIR = Path(__file__).resolve().parent
MAX_LAG = 40


def true_impulse_response(length: int = MAX_LAG + 1) -> np.ndarray:
    """Generate the noise-free impulse response of Example 6.1."""

    input_signal = np.zeros(length)
    input_signal[0] = 1.0
    return simulate_example_6_1(input_signal, np.zeros(length))


def correlation_impulse_estimate(
    input_signal: np.ndarray,
    output_signal: np.ndarray,
    maximum_lag: int = MAX_LAG,
) -> np.ndarray:
    """Estimate the impulse response using (6.9)-(6.11) for white input."""

    input_signal = np.asarray(input_signal, dtype=float)
    output_signal = np.asarray(output_signal, dtype=float)
    input_variance = float(np.mean(input_signal**2))
    estimates = np.empty(maximum_lag + 1)
    for lag in range(maximum_lag + 1):
        estimates[lag] = np.mean(
            output_signal[lag:] * input_signal[: len(input_signal) - lag]
        ) / input_variance
    return estimates


def difference_step_response(step_output: np.ndarray) -> np.ndarray:
    """Apply the step-response difference in equation (6.6)."""

    return np.diff(np.concatenate(([0.0], np.asarray(step_output, dtype=float))))


def rmse(estimate: np.ndarray, truth: np.ndarray) -> float:
    """Return the root mean-square error."""

    return float(np.sqrt(np.mean((estimate - truth) ** 2)))


def make_figure(data: dict[str, np.ndarray], output_path: Path) -> None:
    """Plot pulse, step, correlation, and white-noise experiments."""

    impulse = true_impulse_response()
    pulse_shown = min(80, len(data["pulse_output"]))
    step_shown = min(120, len(data["step_output"]))
    white_shown = min(300, len(data["white_input"]))
    correlation = correlation_impulse_estimate(
        data["white_input"], data["white_output"]
    )
    step_difference = difference_step_response(data["step_output"])

    figure, axes = plt.subplots(2, 2, figsize=(12, 8))
    axes[0, 0].plot(
        data["pulse_output"][:pulse_shown],
        label="noisy pulse output",
        linewidth=0.9,
    )
    axes[0, 0].plot(
        data["pulse_clean"][:pulse_shown],
        label="clean impulse response",
        linewidth=1.5,
    )
    axes[0, 0].set_title("Pulse experiment")
    axes[0, 0].set_xlabel("Sample $t$")
    axes[0, 0].set_ylabel("Output")
    axes[0, 0].legend()

    axes[0, 1].plot(
        data["step_output"][:step_shown],
        label="noisy step output",
        linewidth=0.9,
    )
    axes[0, 1].plot(
        data["step_clean"][:step_shown],
        label="clean step response",
        linewidth=1.5,
    )
    axes[0, 1].set_title("Step experiment")
    axes[0, 1].set_xlabel("Sample $t$")
    axes[0, 1].set_ylabel("Output")
    axes[0, 1].legend()

    lags = np.arange(MAX_LAG + 1)
    axes[1, 0].plot(lags, impulse, color="black", linewidth=1.8, label="true")
    axes[1, 0].plot(
        lags,
        data["pulse_output"][: MAX_LAG + 1],
        label="pulse estimate",
        alpha=0.7,
    )
    axes[1, 0].plot(
        lags,
        step_difference[: MAX_LAG + 1],
        label="step difference",
        alpha=0.7,
    )
    axes[1, 0].plot(lags, correlation, label="correlation estimate")
    axes[1, 0].set_title("Impulse-response estimates")
    axes[1, 0].set_xlabel("Lag $k$")
    axes[1, 0].set_ylabel(r"$\widehat g(k)$")
    axes[1, 0].legend()

    axes[1, 1].plot(
        data["white_input"][:white_shown],
        label="$u(t)$",
        linewidth=0.8,
    )
    axes[1, 1].plot(
        data["white_output"][:white_shown],
        label="$y(t)$",
        linewidth=0.8,
    )
    axes[1, 1].set_title("White-input correlation experiment")
    axes[1, 1].set_xlabel("Sample $t$")
    axes[1, 1].set_ylabel("Signal")
    axes[1, 1].legend()

    for axis in axes.flat:
        axis.grid(True, alpha=0.25)
    figure.suptitle("Chapter 6 Section 6.1: transient and correlation analysis")
    figure.tight_layout()
    figure.savefig(output_path, dpi=180, bbox_inches="tight")
    plt.close(figure)


def analyze(data: dict[str, np.ndarray]) -> dict[str, object]:
    """Compute Section 6.1 diagnostics."""

    truth = true_impulse_response()
    pulse = np.asarray(data["pulse_output"], dtype=float)[: len(truth)]
    step = difference_step_response(data["step_output"])[: len(truth)]
    correlation = correlation_impulse_estimate(
        data["white_input"], data["white_output"]
    )
    return {
        "parameters": {
            "maximum_lag": MAX_LAG,
            "noise_variance": float(data["noise_variance"]),
        },
        "diagnostics": {
            "pulse_rmse": rmse(pulse, truth),
            "step_difference_rmse": rmse(step, truth),
            "correlation_rmse": rmse(correlation, truth),
            "white_input_variance": float(np.var(data["white_input"])),
            "true_static_gain": float(np.sum(truth)),
        },
    }


def run(data_dir: Path, output_dir: Path) -> dict[str, object]:
    """Run the experiment and save the figure and results."""

    data = load_npz(data_dir)
    figure_dir = output_dir / "figures"
    figure_dir.mkdir(parents=True, exist_ok=True)
    figure_path = figure_dir / "transient-and-correlation-analysis.png"
    make_figure(data, figure_path)
    results = analyze(data)
    results["files"] = {
        "figure": repository_reference(figure_path),
        "dataset": repository_reference(data_dir),
    }
    save_json(output_dir / "results.json", results)
    return results


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-dir", type=Path, default=DEFAULT_DATA_DIR)
    parser.add_argument("--output-dir", type=Path, default=DEFAULT_OUTPUT_DIR)
    args = parser.parse_args()
    print(run(args.data_dir, args.output_dir))


if __name__ == "__main__":
    main()

