#!/usr/bin/env python3
"""Simulation 03: sine-wave frequency-response analysis from Section 6.2."""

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
    true_transfer_response,
)


DEFAULT_DATA_DIR = (
    REPOSITORY_ROOT
    / "datasets"
    / "ch06"
    / "synthetic"
    / "sine-wave-frequency-response"
)
DEFAULT_OUTPUT_DIR = Path(__file__).resolve().parent


def estimate_frequency_response(
    time: np.ndarray,
    output_signal: np.ndarray,
    frequency: float,
) -> complex:
    """Estimate gain and phase by projecting onto cosine and sine."""

    regressors = np.column_stack(
        [np.cos(frequency * time), np.sin(frequency * time), np.ones(len(time))]
    )
    coefficients, *_ = np.linalg.lstsq(regressors, output_signal, rcond=None)
    cosine_coefficient, sine_coefficient = coefficients[:2]
    return complex(cosine_coefficient, -sine_coefficient)


def analyze(data: dict[str, np.ndarray]) -> dict[str, object]:
    """Estimate the frequency response at every test frequency."""

    frequencies = np.asarray(data["frequencies"], dtype=float)
    time = np.asarray(data["time"], dtype=float)
    outputs = np.asarray(data["y"], dtype=float)
    estimates = np.array(
        [
            estimate_frequency_response(time, outputs[index], frequency)
            for index, frequency in enumerate(frequencies)
        ]
    )
    truth = true_transfer_response(frequencies)
    magnitude_errors = np.abs(estimates) - np.abs(truth)
    phase_errors = np.angle(estimates * np.conj(truth))
    per_frequency = [
        {
            "omega": float(frequency),
            "estimate_magnitude": float(abs(estimate)),
            "true_magnitude": float(abs(reference)),
            "magnitude_error": float(magnitude_error),
            "phase_error_rad": float(phase_error),
        }
        for frequency, estimate, reference, magnitude_error, phase_error in zip(
            frequencies, estimates, truth, magnitude_errors, phase_errors
        )
    ]
    return {
        "parameters": {
            "n_frequencies": int(len(frequencies)),
            "n_samples_per_frequency": int(len(time)),
            "noise_variance": float(data["noise_variance"]),
        },
        "diagnostics": {
            "magnitude_rmse": float(np.sqrt(np.mean(magnitude_errors**2))),
            "phase_rmse_rad": float(np.sqrt(np.mean(phase_errors**2))),
            "per_frequency": per_frequency,
        },
        "estimate": estimates,
        "truth": truth,
    }


def make_figure(
    frequencies: np.ndarray,
    estimates: np.ndarray,
    output_path: Path,
) -> None:
    """Plot gain and phase from the sine-wave experiments."""

    frequency_grid = np.linspace(0.01, np.pi, 1200)
    truth_grid = true_transfer_response(frequency_grid)
    figure, axes = plt.subplots(2, 1, figsize=(10, 7), sharex=True)
    axes[0].plot(
        frequency_grid,
        np.abs(truth_grid),
        color="black",
        linewidth=1.6,
        label="true magnitude",
    )
    axes[0].scatter(
        frequencies,
        np.abs(estimates),
        color="tab:blue",
        label="sine-wave estimate",
        zorder=3,
    )
    axes[0].set_ylabel("Magnitude")
    axes[0].set_title("Section 6.2: sine-wave frequency-response analysis")
    axes[0].legend()
    axes[0].grid(True, alpha=0.25)

    axes[1].plot(
        frequency_grid,
        np.unwrap(np.angle(truth_grid)),
        color="black",
        linewidth=1.6,
        label="true phase",
    )
    axes[1].scatter(
        frequencies,
        np.unwrap(np.angle(estimates)),
        color="tab:orange",
        label="sine-wave estimate",
        zorder=3,
    )
    axes[1].set_xlabel("Frequency $\\omega$ [rad/sample]")
    axes[1].set_ylabel("Phase [rad]")
    axes[1].legend()
    axes[1].grid(True, alpha=0.25)
    figure.tight_layout()
    figure.savefig(output_path, dpi=180)
    plt.close(figure)


def run(data_dir: Path, output_dir: Path) -> dict[str, object]:
    """Run the experiment and save the figure and results."""

    data = load_npz(data_dir)
    analysis = analyze(data)
    estimate = np.asarray(analysis.pop("estimate"))
    truth = np.asarray(analysis.pop("truth"))
    figure_dir = output_dir / "figures"
    figure_dir.mkdir(parents=True, exist_ok=True)
    figure_path = figure_dir / "sine-wave-frequency-response.png"
    make_figure(data["frequencies"], estimate, figure_path)
    analysis["files"] = {
        "figure": repository_reference(figure_path),
        "dataset": repository_reference(data_dir),
    }
    analysis["diagnostics"]["estimate_is_finite"] = bool(
        np.all(np.isfinite(estimate)) and np.all(np.isfinite(truth))
    )
    save_json(output_dir / "results.json", analysis)
    return analysis


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-dir", type=Path, default=DEFAULT_DATA_DIR)
    parser.add_argument("--output-dir", type=Path, default=DEFAULT_OUTPUT_DIR)
    args = parser.parse_args()
    print(run(args.data_dir, args.output_dir))


if __name__ == "__main__":
    main()

