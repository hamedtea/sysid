#!/usr/bin/env python3
"""Analyze the sinusoidal response of the Chapter 2 synthetic system."""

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
    / "sinusoidal-response"
)


def frequency_response(
    omega: np.ndarray | float, system_gain: float, system_pole: float
) -> np.ndarray | complex:
    """Evaluate G(exp(i omega)) for b q^-1 / (1 - a q^-1)."""

    return (
        system_gain * np.exp(-1j * omega)
        / (1.0 - system_pole * np.exp(-1j * omega))
    )


def load_dataset(data_dir: Path) -> dict[str, np.ndarray]:
    """Load the source dataset without modifying it."""

    data_path = data_dir / "data.npz"
    if not data_path.exists():
        raise FileNotFoundError(
            f"{data_path} does not exist. Generate it first with:\n"
            "python datasets/ch02/synthetic/sinusoidal-response/"
            "generate_data.py"
        )

    with np.load(data_path) as data:
        return {name: data[name] for name in data.files}


def scalar(data: dict[str, np.ndarray], name: str) -> float:
    """Return a scalar stored in an NPZ archive."""

    return float(np.asarray(data[name]).item())


def wrapped_phase_difference(estimated: float, theoretical: float) -> float:
    """Return an angle difference in the interval [-pi, pi]."""

    return float(np.angle(np.exp(1j * (estimated - theoretical))))


def analyze(data: dict[str, np.ndarray]) -> dict[str, object]:
    """Estimate the frequency response and calculate verification metrics."""

    input_signal = np.asarray(data["u"], dtype=float)
    output_signal = np.asarray(data["y"], dtype=float)
    steady_output = np.asarray(data["y_steady"], dtype=float)
    n_samples = len(input_signal)
    dft_bin = int(scalar(data, "dft_bin"))
    sample_period = scalar(data, "sample_period")
    omega0 = scalar(data, "omega0")
    system_gain = scalar(data, "system_gain")
    system_pole = scalar(data, "system_pole")

    input_dft = np.fft.fft(input_signal) / np.sqrt(n_samples)
    output_dft = np.fft.fft(output_signal) / np.sqrt(n_samples)
    estimated_transfer = output_dft[dft_bin] / input_dft[dft_bin]
    theoretical_transfer = frequency_response(
        omega0, system_gain, system_pole
    )

    positive_bin = dft_bin
    negative_bin = n_samples - dft_bin
    target_bins = np.array([positive_bin, negative_bin])
    input_power = np.abs(input_dft) ** 2
    output_power = np.abs(output_dft) ** 2
    input_leakage = 1.0 - np.sum(input_power[target_bins]) / np.sum(
        input_power
    )
    output_leakage = 1.0 - np.sum(output_power[target_bins]) / np.sum(
        output_power
    )

    estimated_gain = float(np.abs(estimated_transfer))
    theoretical_gain = float(np.abs(theoretical_transfer))
    estimated_phase = float(np.angle(estimated_transfer))
    theoretical_phase = float(np.angle(theoretical_transfer))

    return {
        "parameters": {
            "n_samples": n_samples,
            "dft_bin": dft_bin,
            "sample_period": sample_period,
            "omega0_rad_per_sample": omega0,
            "system_gain": system_gain,
            "system_pole": system_pole,
        },
        "theoretical": {
            "transfer_real": float(np.real(theoretical_transfer)),
            "transfer_imag": float(np.imag(theoretical_transfer)),
            "gain": theoretical_gain,
            "phase_rad": theoretical_phase,
            "phase_deg": float(np.degrees(theoretical_phase)),
        },
        "estimated": {
            "transfer_real": float(np.real(estimated_transfer)),
            "transfer_imag": float(np.imag(estimated_transfer)),
            "gain": estimated_gain,
            "phase_rad": estimated_phase,
            "phase_deg": float(np.degrees(estimated_phase)),
        },
        "verification": {
            "complex_transfer_error": float(
                np.abs(estimated_transfer - theoretical_transfer)
            ),
            "gain_error": abs(estimated_gain - theoretical_gain),
            "phase_error_rad": wrapped_phase_difference(
                estimated_phase, theoretical_phase
            ),
            "time_domain_rmse": float(
                np.sqrt(np.mean((output_signal - steady_output) ** 2))
            ),
            "input_dft_leakage_ratio": max(0.0, float(input_leakage)),
            "output_dft_leakage_ratio": max(0.0, float(output_leakage)),
        },
    }


def make_figure(
    data: dict[str, np.ndarray],
    results: dict[str, object],
    figure_path: Path,
) -> None:
    """Create the four-panel sinusoidal-response figure."""

    input_signal = np.asarray(data["u"], dtype=float)
    output_signal = np.asarray(data["y"], dtype=float)
    steady_output = np.asarray(data["y_steady"], dtype=float)
    time = np.asarray(data["t"], dtype=float)
    n_samples = len(input_signal)
    dft_bin = int(scalar(data, "dft_bin"))
    sample_period = scalar(data, "sample_period")
    omega0 = scalar(data, "omega0")
    system_gain = scalar(data, "system_gain")
    system_pole = scalar(data, "system_pole")

    omega_grid = np.linspace(0.0, np.pi, 1200)
    transfer_grid = frequency_response(
        omega_grid, system_gain, system_pole
    )

    input_dft = np.fft.fft(input_signal) / np.sqrt(n_samples)
    output_dft = np.fft.fft(output_signal) / np.sqrt(n_samples)
    positive_omega = (
        2.0
        * np.pi
        * np.fft.rfftfreq(n_samples, d=sample_period)
    )
    positive_input_dft = np.abs(input_dft[: n_samples // 2 + 1])
    positive_output_dft = np.abs(output_dft[: n_samples // 2 + 1])

    figure, axes = plt.subplots(
        2, 2, figsize=(12, 8), constrained_layout=True
    )

    n_plot = min(192, n_samples)
    axes[0, 0].plot(
        time[:n_plot],
        input_signal[:n_plot],
        label=r"input $u(k)$",
        color="tab:orange",
    )
    axes[0, 0].plot(
        time[:n_plot],
        steady_output[:n_plot],
        "--",
        label="theoretical steady state",
        color="tab:green",
        linewidth=2.0,
        zorder=1,
    )
    axes[0, 0].plot(
        time[:n_plot],
        output_signal[:n_plot],
        "o-",
        ms=2.8,
        label=r"simulated output $y(k)$",
        color="tab:blue",
        markerfacecolor="white",
        markeredgewidth=0.8,
        zorder=3,
    )
    axes[0, 0].set_title("Sinusoidal input and output")
    axes[0, 0].set_xlabel("sample time")
    axes[0, 0].set_ylabel("amplitude")
    axes[0, 0].legend(fontsize=8)
    axes[0, 0].grid(alpha=0.25)

    axes[0, 1].plot(
        omega_grid,
        np.abs(transfer_grid),
        color="tab:blue",
        label=r"$|G(e^{\mathrm{i}\omega})|$",
    )
    axes[0, 1].axvline(
        omega0,
        color="tab:red",
        linestyle="--",
        label=r"$\omega_0$",
    )
    axes[0, 1].scatter(
        [omega0],
        [np.abs(frequency_response(omega0, system_gain, system_pole))],
        color="black",
        zorder=3,
    )
    axes[0, 1].set_title("Theoretical gain")
    axes[0, 1].set_xlabel(r"frequency $\omega$ [rad/sample]")
    axes[0, 1].set_ylabel("gain")
    axes[0, 1].legend(fontsize=8)
    axes[0, 1].grid(alpha=0.25)

    axes[1, 0].plot(
        omega_grid,
        np.unwrap(np.angle(transfer_grid)),
        color="tab:purple",
        label=r"$\arg G(e^{\mathrm{i}\omega})$",
    )
    axes[1, 0].axvline(
        omega0,
        color="tab:red",
        linestyle="--",
        label=r"$\omega_0$",
    )
    axes[1, 0].set_title("Theoretical phase")
    axes[1, 0].set_xlabel(r"frequency $\omega$ [rad/sample]")
    axes[1, 0].set_ylabel("phase [rad]")
    axes[1, 0].legend(fontsize=8)
    axes[1, 0].grid(alpha=0.25)

    axes[1, 1].semilogy(
        positive_omega,
        np.maximum(positive_input_dft, 1e-14),
        label=r"$|U_N(\omega)|$",
        color="tab:orange",
    )
    axes[1, 1].semilogy(
        positive_omega,
        np.maximum(positive_output_dft, 1e-14),
        label=r"$|Y_N(\omega)|$",
        color="tab:blue",
    )
    axes[1, 1].axvline(
        omega0,
        color="tab:red",
        linestyle="--",
        label=r"$\omega_0$",
    )
    axes[1, 1].set_title("DFT magnitude")
    axes[1, 1].set_xlabel(r"frequency $\omega$ [rad/sample]")
    axes[1, 1].set_ylabel("magnitude")
    axes[1, 1].set_xlim(0.0, np.pi)
    axes[1, 1].legend(fontsize=8)
    axes[1, 1].grid(alpha=0.25, which="both")

    estimated_gain = results["estimated"]["gain"]
    estimated_phase = results["estimated"]["phase_rad"]
    figure.suptitle(
        "Chapter 2 — Sinusoidal response "
        f"(bin {dft_bin}, gain {estimated_gain:.6f}, "
        f"phase {estimated_phase:.6f} rad)"
    )

    figure_path.parent.mkdir(parents=True, exist_ok=True)
    figure.savefig(figure_path, dpi=160)
    plt.close(figure)


def run_experiment(data_dir: Path, output_dir: Path) -> dict[str, object]:
    """Load data, analyze it, create the figure, and save results."""

    data = load_dataset(data_dir)
    results = analyze(data)
    figure_path = output_dir / "figures" / "sinusoidal-response.png"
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
        description="Run Chapter 2 Simulation 02."
    )
    parser.add_argument(
        "--data-dir",
        type=Path,
        default=DEFAULT_DATA_DIR,
        help="directory containing data.npz",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path(__file__).resolve().parent,
        help="directory for the figure and results.json",
    )
    args = parser.parse_args()
    run_experiment(args.data_dir, args.output_dir)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
