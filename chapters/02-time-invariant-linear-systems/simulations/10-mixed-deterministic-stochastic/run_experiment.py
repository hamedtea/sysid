#!/usr/bin/env python3
"""Verify spectra of a deterministic-plus-stochastic signal."""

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
    / "mixed-deterministic-stochastic"
)


def load_dataset(data_dir: Path) -> dict[str, np.ndarray]:
    """Load the mixed-signal source data."""

    data_path = data_dir / "data.npz"
    if not data_path.exists():
        raise FileNotFoundError(
            f"{data_path} does not exist. Generate it first with:\n"
            "python datasets/ch02/synthetic/"
            "mixed-deterministic-stochastic/generate_data.py"
        )
    with np.load(data_path) as data:
        return {name: data[name] for name in data.files}


def normalized_dft(signal: np.ndarray) -> np.ndarray:
    """Compute the 1/sqrt(N)-normalized finite Fourier transform."""

    return np.fft.fft(signal) / np.sqrt(len(signal))


def averaged_periodogram(
    signal: np.ndarray,
    n_segments: int,
) -> tuple[np.ndarray, np.ndarray]:
    """Average scalar segment periodograms."""

    segment_length = len(signal) // n_segments
    segments = signal[: n_segments * segment_length].reshape(
        n_segments, segment_length
    )
    coefficients = np.fft.fft(segments, axis=1) / np.sqrt(
        segment_length
    )
    omega = 2.0 * np.pi * np.fft.fftfreq(segment_length)
    return omega, np.mean(np.abs(coefficients) ** 2, axis=0)


def noise_spectrum(
    omega: np.ndarray,
    noise_variance: float,
    filter_pole: float,
) -> np.ndarray:
    """Evaluate the continuous spectral component Phi_v."""

    transfer = 1.0 / (
        1.0 - filter_pole * np.exp(-1j * omega)
    )
    return noise_variance * np.abs(transfer) ** 2


def analyze(data: dict[str, np.ndarray]) -> dict[str, object]:
    """Compare the mixed spectrum with the sum of its components."""

    deterministic = np.asarray(data["u"], dtype=float)
    stochastic = np.asarray(data["v"], dtype=float)
    mixed = np.asarray(data["s"], dtype=float)
    n_samples = len(mixed)
    noise_variance = float(np.asarray(data["noise_variance"]).item())
    filter_pole = float(np.asarray(data["noise_filter_pole"]).item())
    n_segments = int(np.asarray(data["n_segments"]).item())
    deterministic_bin = int(
        np.asarray(data["deterministic_bin"]).item()
    )

    omega, mixed_periodogram = averaged_periodogram(
        mixed, n_segments
    )
    segment_length = n_samples // n_segments
    deterministic_coefficients = normalized_dft(
        deterministic[:segment_length]
    )
    deterministic_periodogram = np.abs(deterministic_coefficients) ** 2
    stochastic_theory = noise_spectrum(
        omega, noise_variance, filter_pole
    )
    expected_mixed = deterministic_periodogram + stochastic_theory
    positive = np.arange(len(omega) // 2)
    line_bin = deterministic_bin // n_segments
    excluded = np.ones(len(positive), dtype=bool)
    for offset in (-1, 0, 1):
        index = line_bin + offset
        if 0 <= index < len(excluded):
            excluded[index] = False
    background_error = mixed_periodogram[positive] - expected_mixed[
        positive
    ]
    background_rmse = float(
        np.sqrt(
            np.mean(
                background_error[excluded] ** 2
            )
        )
    )

    return {
        "parameters": {
            "n_samples": n_samples,
            "n_segments": n_segments,
            "segment_length": segment_length,
            "deterministic_bin_full_record": deterministic_bin,
            "deterministic_bin_per_segment": line_bin,
        },
        "spectral_lines": {
            "deterministic_periodogram_peak": float(
                deterministic_periodogram[line_bin]
            ),
            "mixed_periodogram_at_line": float(
                mixed_periodogram[line_bin]
            ),
            "noise_spectrum_at_line": float(
                stochastic_theory[line_bin]
            ),
        },
        "verification": {
            "max_additive_time_domain_error": float(
                np.max(np.abs(mixed - deterministic - stochastic))
            ),
            "background_absolute_rmse": background_rmse,
            "mixed_minus_expected_mean_background": float(
                np.mean(background_error[excluded])
            ),
        },
    }


def make_figure(
    data: dict[str, np.ndarray],
    results: dict[str, object],
    figure_path: Path,
) -> None:
    """Create the mixed deterministic-stochastic spectrum figure."""

    deterministic = np.asarray(data["u"], dtype=float)
    stochastic = np.asarray(data["v"], dtype=float)
    mixed = np.asarray(data["s"], dtype=float)
    n_samples = len(mixed)
    noise_variance = float(np.asarray(data["noise_variance"]).item())
    filter_pole = float(np.asarray(data["noise_filter_pole"]).item())
    n_segments = int(np.asarray(data["n_segments"]).item())

    omega, mixed_periodogram = averaged_periodogram(
        mixed, n_segments
    )
    segment_length = n_samples // n_segments
    deterministic_periodogram = np.abs(
        normalized_dft(deterministic[:segment_length])
    ) ** 2
    stochastic_theory = noise_spectrum(
        omega, noise_variance, filter_pole
    )
    expected_mixed = deterministic_periodogram + stochastic_theory
    positive = np.arange(len(omega) // 2)
    positive_omega = omega[positive]
    time = np.asarray(data["t"], dtype=float)
    line_bin = int(
        np.asarray(data["deterministic_bin"]).item()
    ) // n_segments

    figure, axes = plt.subplots(
        2, 2, figsize=(12, 8), constrained_layout=True
    )

    n_plot = min(500, n_samples)
    axes[0, 0].plot(
        time[:n_plot],
        deterministic[:n_plot],
        label=r"deterministic $u(k)$",
        color="tab:orange",
    )
    axes[0, 0].plot(
        time[:n_plot],
        stochastic[:n_plot],
        label=r"stochastic $v(k)$",
        color="tab:blue",
        alpha=0.8,
    )
    axes[0, 0].plot(
        time[:n_plot],
        mixed[:n_plot],
        label=r"sum $s(k)$",
        color="tab:green",
        alpha=0.75,
    )
    axes[0, 0].set_title("Mixed time-domain signal")
    axes[0, 0].set_xlabel("sample time")
    axes[0, 0].set_ylabel("amplitude")
    axes[0, 0].legend(fontsize=8)
    axes[0, 0].grid(alpha=0.25)

    axes[0, 1].semilogy(
        positive_omega,
        np.maximum(deterministic_periodogram[positive], 1e-14),
        label=r"$I_u(\omega)$",
        color="tab:orange",
    )
    axes[0, 1].semilogy(
        positive_omega,
        stochastic_theory[positive],
        label=r"$\Phi_v(\omega)$",
        color="tab:blue",
    )
    axes[0, 1].axvline(
        positive_omega[line_bin],
        color="tab:red",
        linestyle="--",
        label="deterministic line",
    )
    axes[0, 1].set_title("Component spectral contributions")
    axes[0, 1].set_xlabel(r"frequency $\omega$ [rad/sample]")
    axes[0, 1].set_ylabel("spectral magnitude")
    axes[0, 1].legend(fontsize=8)
    axes[0, 1].grid(alpha=0.25, which="both")

    axes[1, 0].semilogy(
        positive_omega,
        np.maximum(mixed_periodogram[positive], 1e-14),
        label=r"estimated $I_s(\omega)$",
        color="tab:green",
    )
    axes[1, 0].semilogy(
        positive_omega,
        np.maximum(expected_mixed[positive], 1e-14),
        "--",
        label=r"$I_u(\omega)+\Phi_v(\omega)$",
        color="black",
    )
    axes[1, 0].set_title("Mixed spectrum and additive prediction")
    axes[1, 0].set_xlabel(r"frequency $\omega$ [rad/sample]")
    axes[1, 0].set_ylabel("spectral magnitude")
    axes[1, 0].legend(fontsize=8)
    axes[1, 0].grid(alpha=0.25, which="both")

    residual = mixed_periodogram[positive] - expected_mixed[positive]
    axes[1, 1].plot(
        positive_omega,
        residual,
        color="tab:purple",
    )
    axes[1, 1].axhline(0.0, color="black", linewidth=0.8)
    axes[1, 1].axvline(
        positive_omega[line_bin],
        color="tab:red",
        linestyle="--",
    )
    axes[1, 1].set_title("Finite-record mixed-spectrum residual")
    axes[1, 1].set_xlabel(r"frequency $\omega$ [rad/sample]")
    axes[1, 1].set_ylabel("estimated minus predicted")
    axes[1, 1].grid(alpha=0.25)

    figure.suptitle("Chapter 2 — Mixed deterministic and stochastic signal")
    figure_path.parent.mkdir(parents=True, exist_ok=True)
    figure.savefig(figure_path, dpi=160)
    plt.close(figure)


def run_experiment(data_dir: Path, output_dir: Path) -> dict[str, object]:
    """Load, analyze, plot, and save mixed-spectrum results."""

    data = load_dataset(data_dir)
    results = analyze(data)
    figure_path = (
        output_dir / "figures" / "mixed-deterministic-stochastic.png"
    )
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
        description="Run Chapter 2 Simulation 10."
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
