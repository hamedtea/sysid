#!/usr/bin/env python3
"""Simulation 05: compare Table 6.1 spectral-analysis windows."""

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
    lag_window,
    load_npz,
    normalized_dft,
    positive_frequency_slice,
    repository_reference,
    save_json,
    smoothed_transfer_estimate,
    true_transfer_response,
)


DEFAULT_DATA_DIR = (
    REPOSITORY_ROOT
    / "datasets"
    / "ch06"
    / "synthetic"
    / "spectral-analysis-window-comparison"
)
DEFAULT_OUTPUT_DIR = Path(__file__).resolve().parent
WINDOWS = ("Bartlett", "Parzen", "Hamming")
GAMMA = 50


def etfe(input_signal: np.ndarray, output_signal: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Return positive-frequency bins and the raw ETFE."""

    n_samples = len(input_signal)
    indices = positive_frequency_slice(n_samples)
    input_transform = normalized_dft(input_signal)[indices]
    output_transform = normalized_dft(output_signal)[indices]
    estimate = output_transform / input_transform
    omega = 2.0 * np.pi * np.fft.fftfreq(n_samples)[indices]
    return omega, estimate


def complex_rmse(estimate: np.ndarray, truth: np.ndarray) -> float:
    """Return complex frequency-response RMSE."""

    return float(np.sqrt(np.mean(np.abs(estimate - truth) ** 2)))


def analyze(data: dict[str, np.ndarray]) -> dict[str, object]:
    """Compare Bartlett, Parzen, and Hamming at the same gamma."""

    omega, raw_etfe = etfe(data["u"], data["y"])
    truth = true_transfer_response(omega)
    estimates = {
        name: smoothed_transfer_estimate(
            data["u"], data["y"], omega, GAMMA, window=name.lower()
        )
        for name in WINDOWS
    }
    metrics = {
        name: {
            "complex_rmse": complex_rmse(estimate, truth),
            "magnitude_rmse": float(
                np.sqrt(np.mean((np.abs(estimate) - np.abs(truth)) ** 2))
            ),
            "finite_fraction": float(np.mean(np.isfinite(estimate))),
        }
        for name, estimate in estimates.items()
    }
    return {
        "parameters": {
            "gamma": GAMMA,
            "windows": list(WINDOWS),
            "n_samples": int(len(data["u"])),
        },
        "diagnostics": {
            "raw_etfe_complex_rmse": complex_rmse(raw_etfe, truth),
            "window_metrics": metrics,
        },
        "omega": omega,
        "truth": truth,
        "estimates": estimates,
    }


def make_figure(
    data: dict[str, np.ndarray],
    analysis: dict[str, object],
    output_path: Path,
) -> None:
    """Plot window shapes and their transfer-function estimates."""

    omega = np.asarray(analysis["omega"])
    truth = np.asarray(analysis["truth"])
    estimates = analysis["estimates"]
    lags = np.arange(-GAMMA, GAMMA + 1)
    figure, axes = plt.subplots(2, 2, figsize=(12, 8))
    for name in WINDOWS:
        axes[0, 0].plot(lags, lag_window(lags, GAMMA, name.lower()), label=name)
    axes[0, 0].set_title("Table 6.1 lag windows")
    axes[0, 0].set_xlabel("Lag $\\tau$")
    axes[0, 0].set_ylabel("$w_\\gamma(\\tau)$")
    axes[0, 0].legend()

    for name in WINDOWS:
        estimate = np.asarray(estimates[name])
        axes[0, 1].plot(omega, np.abs(estimate), label=name)
    axes[0, 1].plot(omega, np.abs(truth), color="black", linewidth=1.6, label="true")
    axes[0, 1].set_title(fr"Smoothed amplitude, $\gamma={GAMMA}$")
    axes[0, 1].set_xlabel("Frequency $\\omega$ [rad/sample]")
    axes[0, 1].set_ylabel("Magnitude")
    axes[0, 1].legend()

    for name in WINDOWS:
        estimate = np.asarray(estimates[name])
        axes[1, 0].plot(omega, np.unwrap(np.angle(estimate)), label=name)
    axes[1, 0].plot(
        omega,
        np.unwrap(np.angle(truth)),
        color="black",
        linewidth=1.6,
        label="true",
    )
    axes[1, 0].set_title("Smoothed phase")
    axes[1, 0].set_xlabel("Frequency $\\omega$ [rad/sample]")
    axes[1, 0].set_ylabel("Phase [rad]")
    axes[1, 0].legend()

    names = list(WINDOWS)
    values = [
        analysis["diagnostics"]["window_metrics"][name]["magnitude_rmse"]
        for name in names
    ]
    axes[1, 1].bar(names, values, color=["tab:blue", "tab:orange", "tab:green"])
    axes[1, 1].set_title("Magnitude RMSE")
    axes[1, 1].set_ylabel("RMSE")
    axes[1, 1].tick_params(axis="x", rotation=20)

    for axis in axes.flat:
        axis.grid(True, alpha=0.25)
    figure.suptitle("Chapter 6 Section 6.4: Table 6.1 window comparison")
    figure.tight_layout()
    figure.savefig(output_path, dpi=180, bbox_inches="tight")
    plt.close(figure)


def run(data_dir: Path, output_dir: Path) -> dict[str, object]:
    """Run the experiment and save the figure and results."""

    data = load_npz(data_dir)
    analysis = analyze(data)
    figure_dir = output_dir / "figures"
    figure_dir.mkdir(parents=True, exist_ok=True)
    figure_path = figure_dir / "spectral-analysis-window-comparison.png"
    make_figure(data, analysis, figure_path)
    output = {
        "parameters": analysis["parameters"],
        "diagnostics": analysis["diagnostics"],
        "files": {
            "figure": repository_reference(figure_path),
            "dataset": repository_reference(data_dir),
        },
    }
    save_json(output_dir / "results.json", output)
    return output


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-dir", type=Path, default=DEFAULT_DATA_DIR)
    parser.add_argument("--output-dir", type=Path, default=DEFAULT_OUTPUT_DIR)
    args = parser.parse_args()
    print(run(args.data_dir, args.output_dir))


if __name__ == "__main__":
    main()

