#!/usr/bin/env python3
"""Verify the finite Fourier transform, inverse DFT, and Parseval relation."""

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
    / "dft-and-parseval"
)


def load_dataset(data_dir: Path) -> dict[str, np.ndarray]:
    """Load the finite source record."""

    data_path = data_dir / "data.npz"
    if not data_path.exists():
        raise FileNotFoundError(
            f"{data_path} does not exist. Generate it first with:\n"
            "python datasets/ch02/synthetic/dft-and-parseval/"
            "generate_data.py"
        )
    with np.load(data_path) as data:
        return {name: data[name] for name in data.files}


def finite_fourier_transform(signal: np.ndarray) -> np.ndarray:
    """Compute U_N with Ljung's 1/sqrt(N) normalization."""

    return np.fft.fft(signal) / np.sqrt(len(signal))


def inverse_dft(coefficients: np.ndarray) -> np.ndarray:
    """Reconstruct a record from the normalized DFT coefficients."""

    return np.fft.ifft(coefficients * np.sqrt(len(coefficients)))


def analyze(data: dict[str, np.ndarray]) -> dict[str, object]:
    """Calculate DFT, inverse-DFT, and Parseval verification metrics."""

    signal = np.asarray(data["u"], dtype=float)
    n_samples = len(signal)
    sample_period = float(np.asarray(data["sample_period"]).item())
    coefficients = finite_fourier_transform(signal)
    reconstruction = inverse_dft(coefficients)
    time_energy = float(np.sum(np.abs(signal) ** 2))
    frequency_energy = float(np.sum(np.abs(coefficients) ** 2))
    relative_parseval_error = abs(time_energy - frequency_energy) / time_energy
    reconstruction_error = float(
        np.max(np.abs(signal - reconstruction.real))
    )

    positive_coefficients = coefficients[: n_samples // 2 + 1]
    positive_magnitudes = np.abs(positive_coefficients)
    candidate_bins = np.arange(1, n_samples // 2)
    largest = candidate_bins[
        np.argsort(positive_magnitudes[1:-1])[-3:][::-1]
    ]

    return {
        "parameters": {
            "n_samples": n_samples,
            "sample_period": sample_period,
        },
        "energy": {
            "time_domain": time_energy,
            "frequency_domain": frequency_energy,
        },
        "verification": {
            "relative_parseval_error": float(relative_parseval_error),
            "max_inverse_dft_error": reconstruction_error,
        },
        "dominant_positive_bins": [
            {
                "bin": int(index),
                "omega_rad_per_sample": float(
                    2.0 * np.pi * index / n_samples
                ),
                "magnitude": float(positive_magnitudes[index]),
            }
            for index in largest
        ],
    }


def make_figure(
    data: dict[str, np.ndarray],
    results: dict[str, object],
    figure_path: Path,
) -> None:
    """Create the DFT and Parseval figure."""

    signal = np.asarray(data["u"], dtype=float)
    time = np.asarray(data["t"], dtype=float)
    n_samples = len(signal)
    sample_period = float(np.asarray(data["sample_period"]).item())
    coefficients = finite_fourier_transform(signal)
    reconstruction = inverse_dft(coefficients).real
    omega = 2.0 * np.pi * np.fft.fftfreq(
        n_samples, d=sample_period
    )
    shifted_omega = np.fft.fftshift(omega)
    shifted_magnitude = np.fft.fftshift(np.abs(coefficients))

    figure, axes = plt.subplots(
        2, 2, figsize=(12, 8), constrained_layout=True
    )

    axes[0, 0].plot(
        time,
        signal,
        color="tab:blue",
        label=r"record $u(t)$",
    )
    axes[0, 0].plot(
        time,
        data["cosine_component"],
        "--",
        alpha=0.7,
        label="cosine component",
        color="tab:orange",
    )
    axes[0, 0].set_title("Finite time-domain record")
    axes[0, 0].set_xlabel("sample time")
    axes[0, 0].set_ylabel("amplitude")
    axes[0, 0].legend(fontsize=8)
    axes[0, 0].grid(alpha=0.25)

    axes[0, 1].stem(
        shifted_omega,
        shifted_magnitude,
        linefmt="tab:purple",
        markerfmt=".",
        basefmt=" ",
    )
    axes[0, 1].set_title("Magnitude of the normalized DFT")
    axes[0, 1].set_xlabel(r"frequency $\omega$ [rad/sample]")
    axes[0, 1].set_ylabel(r"$|U_N(\omega)|$")
    axes[0, 1].grid(alpha=0.25)

    n_plot = min(128, n_samples)
    axes[1, 0].plot(
        time[:n_plot],
        signal[:n_plot],
        "o",
        ms=3,
        label="original record",
        color="tab:blue",
    )
    axes[1, 0].plot(
        time[:n_plot],
        reconstruction[:n_plot],
        "--",
        label="inverse DFT reconstruction",
        color="tab:green",
    )
    axes[1, 0].set_title("Inverse DFT reconstruction")
    axes[1, 0].set_xlabel("sample time")
    axes[1, 0].set_ylabel("amplitude")
    axes[1, 0].legend(fontsize=8)
    axes[1, 0].grid(alpha=0.25)

    time_energy = results["energy"]["time_domain"]
    frequency_energy = results["energy"]["frequency_domain"]
    axes[1, 1].bar(
        ["time domain", "DFT domain"],
        [time_energy, frequency_energy],
        color=["tab:blue", "tab:orange"],
    )
    axes[1, 1].set_title("Parseval energy check")
    axes[1, 1].set_ylabel("energy")
    axes[1, 1].grid(axis="y", alpha=0.25)
    axes[1, 1].text(
        0.5,
        0.92,
        f"relative error = "
        f"{results['verification']['relative_parseval_error']:.2e}",
        transform=axes[1, 1].transAxes,
        ha="center",
        va="top",
    )

    figure.suptitle("Chapter 2 — DFT and Parseval relation")
    figure_path.parent.mkdir(parents=True, exist_ok=True)
    figure.savefig(figure_path, dpi=160)
    plt.close(figure)


def run_experiment(data_dir: Path, output_dir: Path) -> dict[str, object]:
    """Load, analyze, plot, and save the DFT results."""

    data = load_dataset(data_dir)
    results = analyze(data)
    figure_path = output_dir / "figures" / "dft-and-parseval.png"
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
        description="Run Chapter 2 Simulation 03."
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
