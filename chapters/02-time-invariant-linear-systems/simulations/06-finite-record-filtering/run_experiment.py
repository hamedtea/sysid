#!/usr/bin/env python3
"""Verify the finite-record filtering bound in Theorem 2.1."""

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
    / "finite-record-filtering"
)


def load_dataset(data_dir: Path) -> dict[str, np.ndarray]:
    """Load the finite-record source data."""

    data_path = data_dir / "data.npz"
    if not data_path.exists():
        raise FileNotFoundError(
            f"{data_path} does not exist. Generate it first with:\n"
            "python datasets/ch02/synthetic/finite-record-filtering/"
            "generate_data.py"
        )
    with np.load(data_path) as data:
        return {name: data[name] for name in data.files}


def transfer_function(
    omega: np.ndarray, system_gain: float, system_pole: float
) -> np.ndarray:
    """Evaluate G(exp(i omega)) for the first-order delayed filter."""

    return (
        system_gain * np.exp(-1j * omega)
        / (1.0 - system_pole * np.exp(-1j * omega))
    )


def normalized_dft(signal: np.ndarray) -> np.ndarray:
    """Compute the 1/sqrt(N)-normalized finite Fourier transform."""

    return np.fft.fft(signal) / np.sqrt(len(signal))


def analyze(data: dict[str, np.ndarray]) -> dict[str, object]:
    """Calculate the finite-record remainder and its theorem bound."""

    input_signal = np.asarray(data["w"], dtype=float)
    true_output = np.asarray(data["s_true"], dtype=float)
    finite_output = np.asarray(data["s_finite"], dtype=float)
    n_samples = len(input_signal)
    system_gain = float(np.asarray(data["system_gain"]).item())
    system_pole = float(np.asarray(data["system_pole"]).item())
    input_bound = float(np.asarray(data["input_bound"]).item())

    omega = 2.0 * np.pi * np.arange(n_samples) / n_samples
    input_dft = normalized_dft(input_signal)
    true_output_dft = normalized_dft(true_output)
    theoretical_transfer = transfer_function(
        omega, system_gain, system_pole
    )
    remainder = true_output_dft - theoretical_transfer * input_dft
    c_g = system_gain / (1.0 - system_pole) ** 2
    remainder_bound = 2.0 * input_bound * c_g / np.sqrt(n_samples)

    return {
        "parameters": {
            "n_samples": n_samples,
            "system_gain": system_gain,
            "system_pole": system_pole,
            "input_bound": input_bound,
            "C_G": c_g,
        },
        "theorem_bound": {
            "remainder_bound": remainder_bound,
            "max_observed_remainder": float(np.max(np.abs(remainder))),
            "bound_ratio": float(
                np.max(np.abs(remainder)) / remainder_bound
            ),
        },
        "verification": {
            "max_time_domain_boundary_difference": float(
                np.max(np.abs(true_output - finite_output))
            ),
            "remainder_below_bound": bool(
                np.max(np.abs(remainder)) <= remainder_bound
                * (1.0 + 1e-12)
            ),
        },
    }


def make_figure(
    data: dict[str, np.ndarray],
    results: dict[str, object],
    figure_path: Path,
) -> None:
    """Create the finite-record filtering figure."""

    input_signal = np.asarray(data["w"], dtype=float)
    true_output = np.asarray(data["s_true"], dtype=float)
    finite_output = np.asarray(data["s_finite"], dtype=float)
    n_samples = len(input_signal)
    system_gain = float(np.asarray(data["system_gain"]).item())
    system_pole = float(np.asarray(data["system_pole"]).item())
    input_bound = float(np.asarray(data["input_bound"]).item())
    time = np.asarray(data["t"], dtype=float)

    omega = 2.0 * np.pi * np.arange(n_samples) / n_samples
    remainder = (
        normalized_dft(true_output)
        - transfer_function(omega, system_gain, system_pole)
        * normalized_dft(input_signal)
    )
    c_g = system_gain / (1.0 - system_pole) ** 2
    bound = 2.0 * input_bound * c_g / np.sqrt(n_samples)
    time_difference = true_output - finite_output

    figure, axes = plt.subplots(
        2, 2, figsize=(12, 8), constrained_layout=True
    )

    n_plot = min(160, n_samples)
    axes[0, 0].plot(
        time[:n_plot],
        input_signal[:n_plot],
        label=r"input $w(t)$",
        color="tab:orange",
    )
    axes[0, 0].plot(
        time[:n_plot],
        true_output[:n_plot],
        label=r"true output $s(t)$",
        color="tab:blue",
    )
    axes[0, 0].set_title("Input and filtered output")
    axes[0, 0].set_xlabel("sample time")
    axes[0, 0].set_ylabel("amplitude")
    axes[0, 0].legend(fontsize=8)
    axes[0, 0].grid(alpha=0.25)

    axes[0, 1].plot(
        time[:n_plot],
        true_output[:n_plot],
        label="output with prehistory",
        color="tab:blue",
    )
    axes[0, 1].plot(
        time[:n_plot],
        finite_output[:n_plot],
        "--",
        label="zero-initial finite record",
        color="tab:red",
    )
    axes[0, 1].set_title("Boundary effect in the time domain")
    axes[0, 1].set_xlabel("sample time")
    axes[0, 1].set_ylabel("output")
    axes[0, 1].legend(fontsize=8)
    axes[0, 1].grid(alpha=0.25)

    axes[1, 0].semilogy(
        omega,
        np.maximum(np.abs(remainder), 1e-16),
        color="tab:purple",
        label=r"$|R_N(\omega)|$",
    )
    axes[1, 0].axhline(
        bound,
        color="tab:red",
        linestyle="--",
        label=r"$2C_wC_G/\sqrt{N}$",
    )
    axes[1, 0].set_title("Theorem 2.1 remainder bound")
    axes[1, 0].set_xlabel(r"frequency $\omega$ [rad/sample]")
    axes[1, 0].set_ylabel("remainder magnitude")
    axes[1, 0].legend(fontsize=8)
    axes[1, 0].grid(alpha=0.25, which="both")

    axes[1, 1].plot(
        time[:n_plot],
        time_difference[:n_plot],
        color="tab:green",
    )
    axes[1, 1].axhline(0.0, color="black", linewidth=0.8)
    axes[1, 1].set_title("Finite-record boundary difference")
    axes[1, 1].set_xlabel("sample time")
    axes[1, 1].set_ylabel(r"$s_{\mathrm{true}}-s_{\mathrm{finite}}$")
    axes[1, 1].grid(alpha=0.25)

    figure.suptitle("Chapter 2 — Finite-record filtering")
    figure_path.parent.mkdir(parents=True, exist_ok=True)
    figure.savefig(figure_path, dpi=160)
    plt.close(figure)


def run_experiment(data_dir: Path, output_dir: Path) -> dict[str, object]:
    """Load, analyze, plot, and save finite-record results."""

    data = load_dataset(data_dir)
    results = analyze(data)
    figure_path = output_dir / "figures" / "finite-record-filtering.png"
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
        description="Run Chapter 2 Simulation 06."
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
