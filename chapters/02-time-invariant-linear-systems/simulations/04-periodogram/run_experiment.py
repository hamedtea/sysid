#!/usr/bin/env python3
"""Compute deterministic periodograms for sinusoidal and periodic records."""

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
    / "periodogram"
)


def load_dataset(data_dir: Path) -> dict[str, np.ndarray]:
    """Load the periodogram source records."""

    data_path = data_dir / "data.npz"
    if not data_path.exists():
        raise FileNotFoundError(
            f"{data_path} does not exist. Generate it first with:\n"
            "python datasets/ch02/synthetic/periodogram/"
            "generate_data.py"
        )
    with np.load(data_path) as data:
        return {name: data[name] for name in data.files}


def normalized_dft(signal: np.ndarray) -> np.ndarray:
    """Compute U_N using Ljung's 1/sqrt(N) convention."""

    return np.fft.fft(signal) / np.sqrt(len(signal))


def periodogram(signal: np.ndarray) -> np.ndarray:
    """Compute I_N(omega) = |U_N(omega)|^2."""

    return np.abs(normalized_dft(signal)) ** 2


def shifted_frequency_grid(
    n_samples: int, sample_period: float
) -> np.ndarray:
    """Return frequencies ordered from -pi to pi."""

    frequency = 2.0 * np.pi * np.fft.fftfreq(
        n_samples, d=sample_period
    )
    return np.fft.fftshift(frequency)


def parseval_relative_error(
    signal: np.ndarray, periodogram_values: np.ndarray
) -> float:
    """Compare time-domain energy with the periodogram energy."""

    time_energy = np.sum(np.abs(signal) ** 2)
    frequency_energy = np.sum(periodogram_values)
    return float(abs(time_energy - frequency_energy) / time_energy)


def analyze(data: dict[str, np.ndarray]) -> dict[str, object]:
    """Calculate periodograms and deterministic spectral-line checks."""

    sinusoid = np.asarray(data["sinusoid"], dtype=float)
    periodic_signal = np.asarray(data["periodic_signal"], dtype=float)
    n_samples = len(sinusoid)
    sample_period = float(np.asarray(data["sample_period"]).item())
    sinusoid_bin = int(np.asarray(data["sinusoid_bin"]).item())
    sinusoid_amplitude = float(
        np.asarray(data["sinusoid_amplitude"]).item()
    )
    period = int(np.asarray(data["period"]).item())

    sinusoid_periodogram = periodogram(sinusoid)
    periodic_periodogram = periodogram(periodic_signal)
    sinusoid_peak_value = float(sinusoid_periodogram[sinusoid_bin])
    theoretical_peak_value = sinusoid_amplitude**2 * n_samples / 4.0
    harmonic_spacing = n_samples // period
    bins = np.arange(n_samples)
    harmonic_mask = bins % harmonic_spacing == 0
    off_harmonic_ratio = float(
        np.sum(periodic_periodogram[~harmonic_mask])
        / np.sum(periodic_periodogram)
    )

    largest_sinusoid = np.argsort(sinusoid_periodogram)[-4:][::-1]
    largest_periodic = np.argsort(periodic_periodogram)[-8:][::-1]

    return {
        "parameters": {
            "n_samples": n_samples,
            "sample_period": sample_period,
            "sinusoid_bin": sinusoid_bin,
            "periodic_period": period,
        },
        "sinusoid": {
            "peak_bins": [int(index) for index in largest_sinusoid],
            "measured_peak_periodogram": sinusoid_peak_value,
            "theoretical_peak_periodogram": theoretical_peak_value,
            "relative_peak_error": float(
                abs(sinusoid_peak_value - theoretical_peak_value)
                / theoretical_peak_value
            ),
        },
        "periodic_signal": {
            "harmonic_bin_spacing": harmonic_spacing,
            "largest_bins": [int(index) for index in largest_periodic],
            "off_harmonic_energy_ratio": off_harmonic_ratio,
        },
        "verification": {
            "sinusoid_parseval_relative_error": parseval_relative_error(
                sinusoid, sinusoid_periodogram
            ),
            "periodic_parseval_relative_error": parseval_relative_error(
                periodic_signal, periodic_periodogram
            ),
        },
    }


def make_figure(
    data: dict[str, np.ndarray],
    results: dict[str, object],
    figure_path: Path,
) -> None:
    """Create the four-panel periodogram figure."""

    sinusoid = np.asarray(data["sinusoid"], dtype=float)
    periodic_signal = np.asarray(data["periodic_signal"], dtype=float)
    n_samples = len(sinusoid)
    sample_period = float(np.asarray(data["sample_period"]).item())
    frequency = shifted_frequency_grid(n_samples, sample_period)
    sinusoid_periodogram = np.fft.fftshift(periodogram(sinusoid))
    periodic_periodogram = np.fft.fftshift(periodogram(periodic_signal))

    figure, axes = plt.subplots(
        2, 2, figsize=(12, 8), constrained_layout=True
    )

    time = np.asarray(data["t"], dtype=float)
    n_sinusoid_plot = min(128, n_samples)
    axes[0, 0].plot(
        time[:n_sinusoid_plot],
        sinusoid[:n_sinusoid_plot],
        color="tab:blue",
    )
    axes[0, 0].set_title("DFT-grid sinusoid")
    axes[0, 0].set_xlabel("sample time")
    axes[0, 0].set_ylabel("amplitude")
    axes[0, 0].grid(alpha=0.25)

    axes[0, 1].stem(
        frequency,
        sinusoid_periodogram,
        linefmt="tab:orange",
        markerfmt=".",
        basefmt=" ",
    )
    axes[0, 1].set_title("Periodogram of the sinusoid")
    axes[0, 1].set_xlabel(r"frequency $\omega$ [rad/sample]")
    axes[0, 1].set_ylabel(r"$I_N(\omega)=|U_N(\omega)|^2$")
    axes[0, 1].grid(alpha=0.25)

    n_periodic_plot = min(64, n_samples)
    axes[1, 0].step(
        time[:n_periodic_plot],
        periodic_signal[:n_periodic_plot],
        where="post",
        color="tab:green",
    )
    axes[1, 0].set_title("Periodic signal")
    axes[1, 0].set_xlabel("sample time")
    axes[1, 0].set_ylabel("amplitude")
    axes[1, 0].grid(alpha=0.25)

    axes[1, 1].stem(
        frequency,
        periodic_periodogram,
        linefmt="tab:purple",
        markerfmt=".",
        basefmt=" ",
    )
    axes[1, 1].set_title("Periodogram of the periodic signal")
    axes[1, 1].set_xlabel(r"frequency $\omega$ [rad/sample]")
    axes[1, 1].set_ylabel(r"$I_N(\omega)$")
    axes[1, 1].grid(alpha=0.25)
    axes[1, 1].text(
        0.02,
        0.94,
        "harmonic spacing = "
        f"{results['periodic_signal']['harmonic_bin_spacing']} bins",
        transform=axes[1, 1].transAxes,
        va="top",
    )

    figure.suptitle("Chapter 2 — Periodograms of finite signals")
    figure_path.parent.mkdir(parents=True, exist_ok=True)
    figure.savefig(figure_path, dpi=160)
    plt.close(figure)


def run_experiment(data_dir: Path, output_dir: Path) -> dict[str, object]:
    """Load, analyze, plot, and save periodogram results."""

    data = load_dataset(data_dir)
    results = analyze(data)
    figure_path = output_dir / "figures" / "periodogram.png"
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
        description="Run Chapter 2 Simulation 04."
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
