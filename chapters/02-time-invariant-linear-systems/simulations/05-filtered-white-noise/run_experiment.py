#!/usr/bin/env python3
"""Verify the spectrum of filtered white noise."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


REPOSITORY_ROOT = Path(__file__).resolve().parents[4]
DEFAULT_DATA_DIR = (
    REPOSITORY_ROOT
    / "datasets"
    / "ch02"
    / "synthetic"
    / "filtered-white-noise"
)


def load_dataset(data_dir: Path) -> dict[str, np.ndarray]:
    """Load the filtered-white-noise source data."""

    data_path = data_dir / "data.npz"
    if not data_path.exists():
        raise FileNotFoundError(
            f"{data_path} does not exist. Generate it first with:\n"
            "python datasets/ch02/synthetic/filtered-white-noise/"
            "generate_data.py"
        )
    with np.load(data_path) as data:
        return {name: data[name] for name in data.files}


def theoretical_spectrum(
    omega: np.ndarray | float,
    noise_variance: float,
    filter_pole: float,
) -> np.ndarray | float:
    """Evaluate Phi_v(omega) = lambda |H(exp(i omega))|^2."""

    transfer = 1.0 / (
        1.0 - filter_pole * np.exp(-1j * omega)
    )
    return noise_variance * np.abs(transfer) ** 2


def normalized_dft(signal: np.ndarray) -> np.ndarray:
    """Compute the 1/sqrt(N)-normalized finite Fourier transform."""

    return np.fft.fft(signal) / np.sqrt(len(signal))


def averaged_periodogram(
    signal: np.ndarray,
    n_segments: int,
) -> tuple[np.ndarray, np.ndarray]:
    """Average segment periodograms to reduce stochastic variance."""

    segment_length = len(signal) // n_segments
    trimmed = signal[: n_segments * segment_length]
    segments = trimmed.reshape(n_segments, segment_length)
    coefficients = np.fft.fft(segments, axis=1) / np.sqrt(
        segment_length
    )
    periodograms = np.abs(coefficients) ** 2
    omega = 2.0 * np.pi * np.fft.fftfreq(segment_length)
    return omega, np.mean(periodograms, axis=0)


def analyze(data: dict[str, np.ndarray]) -> dict[str, object]:
    """Compute empirical and theoretical filtered-noise spectra."""

    white_noise = np.asarray(data["e"], dtype=float)
    filtered_noise = np.asarray(data["v"], dtype=float)
    n_samples = len(filtered_noise)
    sample_period = float(np.asarray(data["sample_period"]).item())
    noise_variance = float(np.asarray(data["noise_variance"]).item())
    filter_pole = float(np.asarray(data["filter_pole"]).item())

    coefficients = normalized_dft(filtered_noise)
    raw_periodogram = np.abs(coefficients) ** 2
    full_omega = 2.0 * np.pi * np.fft.fftfreq(
        n_samples, d=sample_period
    )
    full_theory = theoretical_spectrum(
        full_omega, noise_variance, filter_pole
    )

    n_segments = 8
    segment_omega, segment_periodogram = averaged_periodogram(
        filtered_noise, n_segments
    )
    segment_theory = theoretical_spectrum(
        segment_omega, noise_variance, filter_pole
    )
    relative_spectrum_rmse = float(
        np.sqrt(
            np.mean(
                ((segment_periodogram - segment_theory) / segment_theory)
                ** 2
            )
        )
    )
    theoretical_variance = float(noise_variance / (1.0 - filter_pole**2))
    sample_variance = float(np.var(filtered_noise))
    parseval_error = abs(
        np.sum(filtered_noise**2) - np.sum(raw_periodogram)
    ) / np.sum(filtered_noise**2)

    return {
        "parameters": {
            "n_samples": n_samples,
            "sample_period": sample_period,
            "noise_variance": noise_variance,
            "filter_pole": filter_pole,
            "n_averaged_segments": n_segments,
            "segment_length": n_samples // n_segments,
        },
        "variance": {
            "white_noise_sample": float(np.var(white_noise)),
            "white_noise_theoretical": noise_variance,
            "filtered_noise_sample": sample_variance,
            "filtered_noise_theoretical": theoretical_variance,
        },
        "spectrum": {
            "averaged_periodogram_relative_rmse": (
                relative_spectrum_rmse
            ),
            "averaged_periodogram_median_ratio": float(
                np.median(segment_periodogram / segment_theory)
            ),
            "theoretical_spectrum_min": float(np.min(full_theory)),
            "theoretical_spectrum_max": float(np.max(full_theory)),
        },
        "verification": {
            "raw_periodogram_parseval_relative_error": float(
                parseval_error
            ),
        },
    }


def make_figure(
    data: dict[str, np.ndarray],
    results: dict[str, object],
    figure_path: Path,
) -> None:
    """Create the filtered-white-noise spectrum figure."""

    white_noise = np.asarray(data["e"], dtype=float)
    filtered_noise = np.asarray(data["v"], dtype=float)
    n_samples = len(filtered_noise)
    sample_period = float(np.asarray(data["sample_period"]).item())
    noise_variance = float(np.asarray(data["noise_variance"]).item())
    filter_pole = float(np.asarray(data["filter_pole"]).item())

    raw_coefficients = normalized_dft(filtered_noise)
    raw_periodogram = np.abs(raw_coefficients) ** 2
    raw_omega = 2.0 * np.pi * np.fft.fftfreq(
        n_samples, d=sample_period
    )
    positive_indices = np.arange(n_samples // 2)
    positive_raw_omega = (
        2.0 * np.pi * positive_indices / n_samples
    )
    positive_raw_periodogram = raw_periodogram[positive_indices]
    positive_raw_theory = theoretical_spectrum(
        positive_raw_omega, noise_variance, filter_pole
    )

    segment_omega, segment_periodogram = averaged_periodogram(
        filtered_noise, 8
    )
    segment_positive = segment_omega >= 0.0
    positive_segment_omega = segment_omega[segment_positive]
    positive_segment_periodogram = segment_periodogram[segment_positive]
    positive_segment_theory = theoretical_spectrum(
        positive_segment_omega, noise_variance, filter_pole
    )

    figure, axes = plt.subplots(
        2, 2, figsize=(12, 8), constrained_layout=True
    )

    time = np.asarray(data["t"], dtype=float)
    n_plot = min(500, n_samples)
    axes[0, 0].plot(
        time[:n_plot],
        white_noise[:n_plot],
        label=r"white noise $e(k)$",
        color="tab:orange",
        alpha=0.75,
    )
    axes[0, 0].plot(
        time[:n_plot],
        filtered_noise[:n_plot],
        label=r"filtered noise $v(k)$",
        color="tab:blue",
    )
    axes[0, 0].set_title("White noise and filtered output")
    axes[0, 0].set_xlabel("sample time")
    axes[0, 0].set_ylabel("amplitude")
    axes[0, 0].legend(fontsize=8)
    axes[0, 0].grid(alpha=0.25)

    axes[0, 1].semilogy(
        positive_raw_omega,
        np.maximum(positive_raw_periodogram, 1e-14),
        color="tab:orange",
        alpha=0.65,
        label="raw periodogram",
    )
    axes[0, 1].plot(
        positive_raw_omega,
        positive_raw_theory,
        color="black",
        linewidth=2.0,
        label=r"$\Phi_v(\omega)=\lambda|H(e^{\mathrm{i}\omega})|^2$",
    )
    axes[0, 1].set_title("Raw periodogram and theoretical spectrum")
    axes[0, 1].set_xlabel(r"frequency $\omega$ [rad/sample]")
    axes[0, 1].set_ylabel("spectral magnitude")
    axes[0, 1].legend(fontsize=8)
    axes[0, 1].grid(alpha=0.25, which="both")

    axes[1, 0].plot(
        positive_segment_omega,
        positive_segment_periodogram,
        color="tab:blue",
        label="8-segment average",
    )
    axes[1, 0].plot(
        positive_segment_omega,
        positive_segment_theory,
        color="black",
        linewidth=2.0,
        label="theoretical spectrum",
    )
    axes[1, 0].set_title("Averaged periodogram")
    axes[1, 0].set_xlabel(r"frequency $\omega$ [rad/sample]")
    axes[1, 0].set_ylabel(r"$\Phi_v(\omega)$")
    axes[1, 0].legend(fontsize=8)
    axes[1, 0].grid(alpha=0.25)

    ratio = positive_segment_periodogram / positive_segment_theory
    axes[1, 1].plot(
        positive_segment_omega,
        ratio,
        color="tab:purple",
    )
    axes[1, 1].axhline(1.0, color="black", linestyle="--")
    axes[1, 1].set_title("Estimated-to-theoretical spectrum ratio")
    axes[1, 1].set_xlabel(r"frequency $\omega$ [rad/sample]")
    axes[1, 1].set_ylabel("ratio")
    axes[1, 1].set_ylim(0.0, max(2.0, float(np.max(ratio)) * 1.05))
    axes[1, 1].grid(alpha=0.25)

    figure.suptitle("Chapter 2 — Filtered white noise")
    figure_path.parent.mkdir(parents=True, exist_ok=True)
    figure.savefig(figure_path, dpi=160)
    plt.close(figure)


def run_experiment(data_dir: Path, output_dir: Path) -> dict[str, object]:
    """Load, analyze, plot, and save filtered-noise results."""

    data = load_dataset(data_dir)
    results = analyze(data)
    figure_path = output_dir / "figures" / "filtered-white-noise.png"
    make_figure(data, results, figure_path)

    try:
        dataset_reference = str(
            data_dir.resolve().relative_to(REPOSITORY_ROOT)
        )
    except ValueError:
        dataset_reference = str(data_dir.resolve())
    results["dataset"] = dataset_reference
    results["artifacts"] = {
        "figure": str(figure_path.relative_to(output_dir)),
        "results": "results.json",
    }

    output_dir.mkdir(parents=True, exist_ok=True)
    results_path = output_dir / "results.json"
    results_path.write_text(
        json.dumps(results, indent=2) + "\n", encoding="utf-8"
    )
    print(json.dumps(results, indent=2))
    return results


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Run Chapter 2 Simulation 05."
    )
    parser.add_argument(
        "--data-dir",
        type=Path,
        default=DEFAULT_DATA_DIR,
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path(__file__).resolve().parent,
    )
    args = parser.parse_args()
    run_experiment(args.data_dir, args.output_dir)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
