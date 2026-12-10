#!/usr/bin/env python3
"""Verify spectral factorization for a stable minimum-phase ARMA model."""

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
    / "spectral-factorization-arma"
)


def load_dataset(data_dir: Path) -> dict[str, np.ndarray]:
    """Load the ARMA source record."""

    data_path = data_dir / "data.npz"
    if not data_path.exists():
        raise FileNotFoundError(
            f"{data_path} does not exist. Generate it first with:\n"
            "python datasets/ch02/synthetic/"
            "spectral-factorization-arma/generate_data.py"
        )
    with np.load(data_path) as data:
        return {name: data[name] for name in data.files}


def numerator(
    omega: np.ndarray | float, ma_coefficient: float
) -> np.ndarray | complex:
    """Evaluate C(exp(i omega)) = 1 + c exp(-i omega)."""

    return 1.0 + ma_coefficient * np.exp(-1j * omega)


def denominator(
    omega: np.ndarray | float, ar_coefficient: float
) -> np.ndarray | complex:
    """Evaluate A(exp(i omega)) = 1 - a exp(-i omega)."""

    return 1.0 - ar_coefficient * np.exp(-1j * omega)


def transfer_factor(
    omega: np.ndarray | float,
    ar_coefficient: float,
    ma_coefficient: float,
) -> np.ndarray | complex:
    """Evaluate H(exp(i omega)) = C(exp(i omega))/A(exp(i omega))."""

    return numerator(omega, ma_coefficient) / denominator(
        omega, ar_coefficient
    )


def normalized_dft(signal: np.ndarray) -> np.ndarray:
    """Compute the 1/sqrt(N)-normalized finite Fourier transform."""

    return np.fft.fft(signal) / np.sqrt(len(signal))


def averaged_periodogram(
    signal: np.ndarray,
    n_segments: int,
) -> tuple[np.ndarray, np.ndarray]:
    """Average periodograms over contiguous segments."""

    segment_length = len(signal) // n_segments
    segments = signal[: n_segments * segment_length].reshape(
        n_segments, segment_length
    )
    coefficients = np.fft.fft(segments, axis=1) / np.sqrt(
        segment_length
    )
    omega = 2.0 * np.pi * np.fft.fftfreq(segment_length)
    return omega, np.mean(np.abs(coefficients) ** 2, axis=0)


def analyze(data: dict[str, np.ndarray]) -> dict[str, object]:
    """Calculate theoretical, empirical, and factorization quantities."""

    signal = np.asarray(data["v"], dtype=float)
    n_samples = len(signal)
    noise_variance = float(np.asarray(data["noise_variance"]).item())
    ar_coefficient = float(np.asarray(data["ar_coefficient"]).item())
    ma_coefficient = float(np.asarray(data["ma_coefficient"]).item())

    omega = 2.0 * np.pi * np.arange(n_samples) / n_samples
    h = transfer_factor(omega, ar_coefficient, ma_coefficient)
    theoretical_spectrum = noise_variance * np.abs(h) ** 2
    direct_factorized = (
        noise_variance
        * np.abs(numerator(omega, ma_coefficient)) ** 2
        / np.abs(denominator(omega, ar_coefficient)) ** 2
    )
    segment_omega, segment_periodogram = averaged_periodogram(
        signal, 16
    )
    segment_theory = noise_variance * np.abs(
        transfer_factor(segment_omega, ar_coefficient, ma_coefficient)
    ) ** 2
    positive = np.arange(len(segment_omega) // 2)

    pole = ar_coefficient
    zero = -ma_coefficient
    return {
        "parameters": {
            "n_samples": n_samples,
            "noise_variance": noise_variance,
            "ar_coefficient": ar_coefficient,
            "ma_coefficient": ma_coefficient,
            "n_averaged_segments": 16,
        },
        "factorization": {
            "pole": pole,
            "zero": zero,
            "pole_inside_unit_circle": bool(abs(pole) < 1.0),
            "zero_inside_unit_circle": bool(abs(zero) < 1.0),
            "max_factorization_error": float(
                np.max(np.abs(theoretical_spectrum - direct_factorized))
            ),
        },
        "spectrum": {
            "theoretical_min": float(np.min(theoretical_spectrum)),
            "theoretical_max": float(np.max(theoretical_spectrum)),
            "averaged_periodogram_relative_rmse": float(
                np.sqrt(
                    np.mean(
                        (
                            (segment_periodogram[positive]
                             - segment_theory[positive])
                            / segment_theory[positive]
                        )
                        ** 2
                    )
                )
            ),
        },
    }


def make_figure(
    data: dict[str, np.ndarray],
    results: dict[str, object],
    figure_path: Path,
) -> None:
    """Create the spectral-factorization figure."""

    signal = np.asarray(data["v"], dtype=float)
    white_noise = np.asarray(data["e"], dtype=float)
    n_samples = len(signal)
    noise_variance = float(np.asarray(data["noise_variance"]).item())
    ar_coefficient = float(np.asarray(data["ar_coefficient"]).item())
    ma_coefficient = float(np.asarray(data["ma_coefficient"]).item())
    time = np.asarray(data["t"], dtype=float)

    omega = np.linspace(0.0, np.pi, 1200)
    c = numerator(omega, ma_coefficient)
    a = denominator(omega, ar_coefficient)
    theoretical = noise_variance * np.abs(c / a) ** 2
    ma_factor = noise_variance * np.abs(c) ** 2
    ar_factor = 1.0 / np.abs(a) ** 2
    segment_omega, segment_periodogram = averaged_periodogram(
        signal, 16
    )
    positive = np.arange(len(segment_omega) // 2)

    figure, axes = plt.subplots(
        2, 2, figsize=(12, 8), constrained_layout=True
    )

    n_plot = min(500, n_samples)
    axes[0, 0].plot(
        time[:n_plot],
        white_noise[:n_plot],
        color="tab:orange",
        alpha=0.7,
        label=r"$e(k)$",
    )
    axes[0, 0].plot(
        time[:n_plot],
        signal[:n_plot],
        color="tab:blue",
        label=r"$v(k)$",
    )
    axes[0, 0].set_title("ARMA process")
    axes[0, 0].set_xlabel("sample time")
    axes[0, 0].set_ylabel("amplitude")
    axes[0, 0].legend(fontsize=8)
    axes[0, 0].grid(alpha=0.25)

    axes[0, 1].semilogy(
        omega,
        theoretical,
        color="black",
        linewidth=2.0,
        label="theoretical spectrum",
    )
    axes[0, 1].semilogy(
        segment_omega[positive],
        segment_periodogram[positive],
        color="tab:blue",
        alpha=0.7,
        label="averaged periodogram",
    )
    axes[0, 1].set_title("ARMA spectrum")
    axes[0, 1].set_xlabel(r"frequency $\omega$ [rad/sample]")
    axes[0, 1].set_ylabel("spectral magnitude")
    axes[0, 1].legend(fontsize=8)
    axes[0, 1].grid(alpha=0.25, which="both")

    axes[1, 0].plot(
        omega,
        ma_factor,
        label=r"$\lambda|C(e^{\mathrm{i}\omega})|^2$",
        color="tab:orange",
    )
    axes[1, 0].plot(
        omega,
        ar_factor,
        label=r"$|A(e^{\mathrm{i}\omega})|^{-2}$",
        color="tab:green",
    )
    axes[1, 0].plot(
        omega,
        theoretical,
        label=r"$\Phi_v(\omega)$",
        color="tab:blue",
        linewidth=2.0,
    )
    axes[1, 0].set_title("Spectral factorization")
    axes[1, 0].set_xlabel(r"frequency $\omega$ [rad/sample]")
    axes[1, 0].set_ylabel("factor magnitude")
    axes[1, 0].legend(fontsize=8)
    axes[1, 0].grid(alpha=0.25)

    theta = np.linspace(0.0, 2.0 * np.pi, 400)
    axes[1, 1].plot(
        np.cos(theta),
        np.sin(theta),
        "k--",
        linewidth=0.8,
    )
    axes[1, 1].scatter(
        [results["factorization"]["pole"]],
        [0.0],
        color="tab:blue",
        s=60,
        label="pole",
    )
    axes[1, 1].scatter(
        [results["factorization"]["zero"]],
        [0.0],
        color="tab:red",
        marker="x",
        s=70,
        label="zero",
    )
    axes[1, 1].axhline(0.0, color="gray", linewidth=0.8)
    axes[1, 1].axvline(0.0, color="gray", linewidth=0.8)
    axes[1, 1].set_aspect("equal")
    axes[1, 1].set_xlim(-1.2, 1.2)
    axes[1, 1].set_ylim(-1.2, 1.2)
    axes[1, 1].set_title("Pole-zero locations")
    axes[1, 1].set_xlabel("real axis")
    axes[1, 1].set_ylabel("imaginary axis")
    axes[1, 1].legend(fontsize=8)
    axes[1, 1].grid(alpha=0.25)

    figure.suptitle("Chapter 2 — Spectral factorization and ARMA")
    figure_path.parent.mkdir(parents=True, exist_ok=True)
    figure.savefig(figure_path, dpi=160)
    plt.close(figure)


def run_experiment(data_dir: Path, output_dir: Path) -> dict[str, object]:
    """Load, analyze, plot, and save ARMA results."""

    data = load_dataset(data_dir)
    results = analyze(data)
    figure_path = output_dir / "figures" / "spectral-factorization-arma.png"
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
        description="Run Chapter 2 Simulation 09."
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
