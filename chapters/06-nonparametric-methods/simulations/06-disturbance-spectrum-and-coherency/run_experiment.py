#!/usr/bin/env python3
"""Simulation 06: residual spectrum and coherency from Section 6.5."""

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
    smoothed_cross_spectrum,
    smoothed_spectrum,
    smoothed_transfer_estimate,
)


DEFAULT_DATA_DIR = (
    REPOSITORY_ROOT
    / "datasets"
    / "ch06"
    / "synthetic"
    / "disturbance-spectrum-and-coherency"
)
DEFAULT_OUTPUT_DIR = Path(__file__).resolve().parent
GAMMA = 50


def estimate_residual(
    input_signal: np.ndarray,
    output_signal: np.ndarray,
    gamma: int = GAMMA,
) -> np.ndarray:
    """Form residuals from the smoothed transfer estimate in (6.76)."""

    n_samples = len(input_signal)
    omega = 2.0 * np.pi * np.fft.fftfreq(n_samples)
    input_transform = normalized_dft(input_signal)
    output_transform = normalized_dft(output_signal)
    transfer_estimate = smoothed_transfer_estimate(
        input_signal,
        output_signal,
        omega,
        gamma,
        window="parzen",
    )
    residual_transform = output_transform - transfer_estimate * input_transform
    return np.fft.ifft(residual_transform * np.sqrt(n_samples)).real


def true_disturbance_spectrum(omega: np.ndarray) -> np.ndarray:
    """Return the spectrum of v=A^{-1}e for unit-variance equation noise."""

    delay = np.exp(-1j * np.asarray(omega, dtype=float))
    denominator = 1.0 - 1.55 * delay + 0.70 * delay**2
    return 1.0 / np.abs(denominator) ** 2


def analyze(data: dict[str, np.ndarray]) -> dict[str, object]:
    """Estimate disturbance spectrum and coherency."""

    input_signal = np.asarray(data["u"], dtype=float)
    output_signal = np.asarray(data["y"], dtype=float)
    disturbance = np.asarray(data["v"], dtype=float)
    residual = estimate_residual(input_signal, output_signal)
    indices = positive_frequency_slice(len(input_signal))
    omega = 2.0 * np.pi * np.fft.fftfreq(len(input_signal))[indices]
    input_spectrum = smoothed_spectrum(input_signal, omega, GAMMA)
    output_spectrum = smoothed_spectrum(output_signal, omega, GAMMA)
    residual_spectrum = smoothed_spectrum(residual, omega, GAMMA)
    cross_spectrum = smoothed_cross_spectrum(
        output_signal, input_signal, omega, GAMMA
    )
    true_spectrum = true_disturbance_spectrum(omega)
    denominator = np.maximum(output_spectrum * input_spectrum, 1e-12)
    coherency = np.clip(np.abs(cross_spectrum) ** 2 / denominator, 0.0, 1.0)
    return {
        "parameters": {
            "gamma": GAMMA,
            "positive_frequency_bins": int(len(omega)),
        },
        "diagnostics": {
            "residual_rmse_against_known_disturbance": float(
                np.sqrt(np.mean((residual - disturbance) ** 2))
            ),
            "residual_disturbance_correlation": float(
                np.corrcoef(residual, disturbance)[0, 1]
            ),
            "mean_residual_spectrum": float(np.mean(residual_spectrum)),
            "true_disturbance_spectrum_mean": float(np.mean(true_spectrum)),
            "residual_spectrum_rmse_from_true_spectrum": float(
                np.sqrt(np.mean((residual_spectrum - true_spectrum) ** 2))
            ),
            "coherency_min": float(np.min(coherency)),
            "coherency_max": float(np.max(coherency)),
            "coherency_mean": float(np.mean(coherency)),
        },
        "frequency": omega,
        "residual": residual,
        "input_spectrum": input_spectrum,
        "output_spectrum": output_spectrum,
        "residual_spectrum": residual_spectrum,
        "true_disturbance_spectrum": true_spectrum,
        "coherency": coherency,
    }


def make_figure(
    data: dict[str, np.ndarray],
    analysis: dict[str, object],
    output_path: Path,
) -> None:
    """Plot residuals, spectra, and coherency."""

    frequency = np.asarray(analysis["frequency"])
    residual = np.asarray(analysis["residual"])
    residual_spectrum = np.asarray(analysis["residual_spectrum"])
    true_spectrum = np.asarray(analysis["true_disturbance_spectrum"])
    coherency = np.asarray(analysis["coherency"])
    shown = min(300, len(residual))
    figure, axes = plt.subplots(2, 2, figsize=(12, 8))
    axes[0, 0].plot(
        data["v"][:shown],
        label="known disturbance $v(t)$",
        linewidth=0.8,
    )
    axes[0, 0].plot(
        residual[:shown],
        label="estimated residual $\\widehat v(t)$",
        linewidth=0.8,
    )
    axes[0, 0].set_title("Residual reconstruction")
    axes[0, 0].set_xlabel("Sample $t$")
    axes[0, 0].set_ylabel("Signal")
    axes[0, 0].legend()

    axes[0, 1].semilogy(
        frequency,
        np.maximum(np.asarray(analysis["input_spectrum"]), 1e-8),
        label="$\\widehat\\Phi_u$",
    )
    axes[0, 1].semilogy(
        frequency,
        np.maximum(np.asarray(analysis["output_spectrum"]), 1e-8),
        label="$\\widehat\\Phi_y$",
    )
    axes[0, 1].set_title("Smoothed input and output spectra")
    axes[0, 1].set_xlabel("Frequency $\\omega$ [rad/sample]")
    axes[0, 1].set_ylabel("Spectrum")
    axes[0, 1].legend()

    axes[1, 0].plot(frequency, residual_spectrum, label="$\\widehat\\Phi_v$")
    axes[1, 0].plot(
        frequency,
        true_spectrum,
        color="black",
        linewidth=1.4,
        label="true $\\Phi_v=|A^{-1}|^2$",
    )
    axes[1, 0].set_title("Estimated disturbance spectrum")
    axes[1, 0].set_xlabel("Frequency $\\omega$ [rad/sample]")
    axes[1, 0].set_ylabel("Spectrum")
    axes[1, 0].legend()

    axes[1, 1].plot(frequency, coherency, color="tab:purple")
    axes[1, 1].set_ylim(-0.02, 1.02)
    axes[1, 1].set_title("Input-output coherency")
    axes[1, 1].set_xlabel("Frequency $\\omega$ [rad/sample]")
    axes[1, 1].set_ylabel("$|R_{yu}(\\omega)|^2$")

    for axis in axes.flat:
        axis.grid(True, alpha=0.25)
    figure.suptitle("Chapter 6 Section 6.5: disturbance spectrum and coherency")
    figure.tight_layout()
    figure.savefig(output_path, dpi=180, bbox_inches="tight")
    plt.close(figure)


def run(data_dir: Path, output_dir: Path) -> dict[str, object]:
    """Run the experiment and save the figure and results."""

    data = load_npz(data_dir)
    analysis = analyze(data)
    figure_dir = output_dir / "figures"
    figure_dir.mkdir(parents=True, exist_ok=True)
    figure_path = figure_dir / "disturbance-spectrum-and-coherency.png"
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

