#!/usr/bin/env python3
"""Simulation 01: Ljung's Chapter 6 Example 6.1."""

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
    / "example-6-1-input-output-signals"
)
DEFAULT_OUTPUT_DIR = Path(__file__).resolve().parent
GAMMAS = (10, 50, 200)


def compute_etfe(
    input_signal: np.ndarray,
    output_signal: np.ndarray,
) -> dict[str, np.ndarray]:
    """Compute the ETFE in equations (6.24) and (6.81)."""

    input_dft = normalized_dft(input_signal)
    output_dft = normalized_dft(output_signal)
    n_samples = len(input_signal)
    indices = positive_frequency_slice(n_samples)
    omega = 2.0 * np.pi * np.fft.fftfreq(n_samples)[indices]
    input_slice = input_dft[indices]
    output_slice = output_dft[indices]
    valid = np.abs(input_slice) > 1e-10
    etfe = np.full(indices.shape, np.nan + 0j, dtype=complex)
    etfe[valid] = output_slice[valid] / input_slice[valid]
    return {
        "indices": indices,
        "omega": omega,
        "input_dft": input_slice,
        "output_dft": output_slice,
        "etfe": etfe,
        "valid": valid,
    }


def complex_rmse(estimate: np.ndarray, truth: np.ndarray) -> float:
    """Return RMSE of a complex-valued frequency response."""

    finite = np.isfinite(estimate) & np.isfinite(truth)
    return float(np.sqrt(np.mean(np.abs(estimate[finite] - truth[finite]) ** 2)))


def magnitude_rmse(estimate: np.ndarray, truth: np.ndarray) -> float:
    """Return RMSE between frequency-response magnitudes."""

    finite = np.isfinite(estimate) & np.isfinite(truth)
    return float(
        np.sqrt(np.mean((np.abs(estimate[finite]) - np.abs(truth[finite])) ** 2))
    )


def make_input_output_figure(
    input_signal: np.ndarray,
    output_signal: np.ndarray,
    output_path: Path,
) -> None:
    """Plot the input-output record corresponding to Figure 6.2."""

    shown = min(300, len(input_signal))
    time = np.arange(shown)
    figure, axes = plt.subplots(2, 1, figsize=(10, 6), sharex=True)
    axes[0].step(time, input_signal[:shown], where="mid", color="tab:blue")
    axes[0].set_ylabel("$u(t)$")
    axes[0].set_title("Example 6.1: PRBS input and measured output")
    axes[0].grid(True, alpha=0.25)
    axes[1].plot(time, output_signal[:shown], color="tab:orange", linewidth=0.9)
    axes[1].set_xlabel("Sample $t$")
    axes[1].set_ylabel("$y(t)$")
    axes[1].grid(True, alpha=0.25)
    figure.tight_layout()
    figure.savefig(output_path, dpi=180)
    plt.close(figure)


def make_frequency_figure(
    omega: np.ndarray,
    etfe: np.ndarray,
    truth: np.ndarray,
    smoothed: dict[int, np.ndarray],
    output_path: Path,
) -> None:
    """Plot ETFE and Parzen-smoothed estimates corresponding to Figures 6.3-6.4."""

    figure, axes = plt.subplots(2, 2, figsize=(12, 8))
    positive = omega > 0.0
    plot_omega = omega[positive]
    truth_plot = truth[positive]
    etfe_plot = etfe[positive]

    axes[0, 0].loglog(
        plot_omega,
        np.maximum(np.abs(etfe_plot), 1e-5),
        color="0.45",
        linewidth=0.8,
        label="ETFE",
    )
    axes[0, 0].loglog(
        plot_omega,
        np.maximum(np.abs(truth_plot), 1e-5),
        color="black",
        linewidth=1.5,
        label="true $|G(e^{\\mathrm{i}\\omega})|$",
    )
    axes[0, 0].set_title("Raw ETFE amplitude")
    axes[0, 0].set_ylabel("Magnitude")
    axes[0, 0].legend()

    axes[0, 1].semilogx(
        plot_omega,
        np.unwrap(np.angle(etfe_plot)),
        color="0.45",
        linewidth=0.8,
        label="ETFE",
    )
    axes[0, 1].semilogx(
        plot_omega,
        np.unwrap(np.angle(truth_plot)),
        color="black",
        linewidth=1.5,
        label="true response",
    )
    axes[0, 1].set_title("Raw ETFE phase")
    axes[0, 1].set_ylabel("Phase [rad]")
    axes[0, 1].legend()

    for gamma, estimate in smoothed.items():
        estimate_plot = estimate[positive]
        axes[1, 0].loglog(
            plot_omega,
            np.maximum(np.abs(estimate_plot), 1e-5),
            linewidth=1.1,
            label=fr"$\gamma={gamma}$",
        )
        axes[1, 1].semilogx(
            plot_omega,
            np.unwrap(np.angle(estimate_plot)),
            linewidth=1.1,
            label=fr"$\gamma={gamma}$",
        )
    axes[1, 0].loglog(
        plot_omega,
        np.maximum(np.abs(truth_plot), 1e-5),
        color="black",
        linewidth=1.5,
        label="true response",
    )
    axes[1, 1].semilogx(
        plot_omega,
        np.unwrap(np.angle(truth_plot)),
        color="black",
        linewidth=1.5,
        label="true response",
    )
    axes[1, 0].set_title("Parzen-smoothed amplitude")
    axes[1, 1].set_title("Parzen-smoothed phase")
    axes[1, 0].set_xlabel("Frequency $\\omega$ [rad/sample]")
    axes[1, 1].set_xlabel("Frequency $\\omega$ [rad/sample]")
    axes[1, 0].set_ylabel("Magnitude")
    axes[1, 1].set_ylabel("Phase [rad]")
    axes[1, 0].legend()
    axes[1, 1].legend()
    for axis in axes.flat:
        axis.grid(True, alpha=0.25)
    figure.suptitle("Example 6.1: ETFE and spectral-analysis estimates", y=1.01)
    figure.tight_layout()
    figure.savefig(output_path, dpi=180, bbox_inches="tight")
    plt.close(figure)


def analyze(data: dict[str, np.ndarray]) -> dict[str, object]:
    """Compute reproducible diagnostics for Example 6.1."""

    input_signal = np.asarray(data["u"], dtype=float)
    output_signal = np.asarray(data["y"], dtype=float)
    etfe_data = compute_etfe(input_signal, output_signal)
    omega = etfe_data["omega"]
    truth = true_transfer_response(omega)
    etfe = etfe_data["etfe"]
    smoothed = {
        gamma: smoothed_transfer_estimate(
            input_signal,
            output_signal,
            omega,
            gamma,
        )
        for gamma in GAMMAS
    }

    smoothed_metrics: dict[str, dict[str, float]] = {}
    for gamma, estimate in smoothed.items():
        smoothed_metrics[str(gamma)] = {
            "complex_rmse": complex_rmse(estimate, truth),
            "magnitude_rmse": magnitude_rmse(estimate, truth),
            "finite_fraction": float(np.mean(np.isfinite(estimate))),
        }

    return {
        "parameters": {
            "n_samples": int(len(input_signal)),
            "noise_variance": float(data["noise_variance"]),
            "parzen_gamma_values": list(GAMMAS),
            "positive_frequency_bins": int(len(omega)),
        },
        "diagnostics": {
            "input_mean": float(np.mean(input_signal)),
            "input_rms": float(np.sqrt(np.mean(input_signal**2))),
            "output_mean": float(np.mean(output_signal)),
            "output_rms": float(np.sqrt(np.mean(output_signal**2))),
            "etfe_valid_fraction": float(np.mean(etfe_data["valid"])),
            "etfe_complex_rmse": complex_rmse(etfe, truth),
            "etfe_magnitude_rmse": magnitude_rmse(etfe, truth),
            "smoothed": smoothed_metrics,
        },
    }


def run(data_dir: Path, output_dir: Path) -> dict[str, object]:
    """Run the simulation, save figures, and return the result dictionary."""

    data = load_npz(data_dir)
    input_signal = np.asarray(data["u"], dtype=float)
    output_signal = np.asarray(data["y"], dtype=float)
    etfe_data = compute_etfe(input_signal, output_signal)
    omega = etfe_data["omega"]
    truth = true_transfer_response(omega)
    smoothed = {
        gamma: smoothed_transfer_estimate(
            input_signal,
            output_signal,
            omega,
            gamma,
        )
        for gamma in GAMMAS
    }

    figure_dir = output_dir / "figures"
    figure_dir.mkdir(parents=True, exist_ok=True)
    input_output_figure = figure_dir / "example-6-1-input-output.png"
    frequency_figure = figure_dir / "example-6-1-etfe-and-smoothed-estimates.png"
    make_input_output_figure(input_signal, output_signal, input_output_figure)
    make_frequency_figure(
        omega,
        etfe_data["etfe"],
        truth,
        smoothed,
        frequency_figure,
    )

    results = analyze(data)
    results["files"] = {
        "input_output_figure": repository_reference(input_output_figure),
        "frequency_figure": repository_reference(frequency_figure),
        "dataset": repository_reference(data_dir),
    }
    save_json(output_dir / "results.json", results)
    return results


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-dir", type=Path, default=DEFAULT_DATA_DIR)
    parser.add_argument("--output-dir", type=Path, default=DEFAULT_OUTPUT_DIR)
    args = parser.parse_args()
    results = run(args.data_dir, args.output_dir)
    print(results)


if __name__ == "__main__":
    main()

