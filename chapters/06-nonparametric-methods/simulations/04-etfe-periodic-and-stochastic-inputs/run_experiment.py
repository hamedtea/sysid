#!/usr/bin/env python3
"""Simulation 04: periodic and stochastic ETFE properties from Section 6.3."""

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
    true_transfer_response,
)


DEFAULT_DATA_DIR = (
    REPOSITORY_ROOT
    / "datasets"
    / "ch06"
    / "synthetic"
    / "etfe-periodic-and-stochastic-inputs"
)
DEFAULT_OUTPUT_DIR = Path(__file__).resolve().parent
INPUT_THRESHOLD = 1e-7


def compute_etfe(input_signal: np.ndarray, output_signal: np.ndarray) -> dict[str, np.ndarray]:
    """Compute the ETFE and identify excited positive-frequency bins."""

    n_samples = len(input_signal)
    input_dft = normalized_dft(input_signal)
    output_dft = normalized_dft(output_signal)
    indices = positive_frequency_slice(n_samples)
    input_slice = input_dft[indices]
    output_slice = output_dft[indices]
    valid = np.abs(input_slice) > INPUT_THRESHOLD
    estimate = np.full(len(indices), np.nan + 0j)
    estimate[valid] = output_slice[valid] / input_slice[valid]
    omega = 2.0 * np.pi * np.fft.fftfreq(n_samples)[indices]
    return {
        "omega": omega,
        "input_dft": input_slice,
        "etfe": estimate,
        "valid": valid,
    }


def complex_rmse(estimate: np.ndarray, truth: np.ndarray, valid: np.ndarray) -> float:
    """Compute complex ETFE RMSE over excited bins."""

    return float(np.sqrt(np.mean(np.abs(estimate[valid] - truth[valid]) ** 2)))


def analyze(data: dict[str, np.ndarray]) -> dict[str, object]:
    """Compare ETFE excitation and error for both input classes."""

    periodic = compute_etfe(data["u_periodic"], data["y_periodic"])
    stochastic = compute_etfe(data["u_stochastic"], data["y_stochastic"])
    truth = true_transfer_response(periodic["omega"])
    return {
        "parameters": {
            "n_samples": int(data["n_samples"]),
            "period": int(data["period"]),
            "input_threshold": INPUT_THRESHOLD,
        },
        "diagnostics": {
            "periodic_valid_bins": int(np.sum(periodic["valid"])),
            "periodic_valid_fraction": float(np.mean(periodic["valid"])),
            "stochastic_valid_bins": int(np.sum(stochastic["valid"])),
            "stochastic_valid_fraction": float(np.mean(stochastic["valid"])),
            "periodic_complex_rmse": complex_rmse(
                periodic["etfe"], truth, periodic["valid"]
            ),
            "stochastic_complex_rmse": complex_rmse(
                stochastic["etfe"], truth, stochastic["valid"]
            ),
            "periodic_input_spectral_floor": float(
                np.max(np.abs(periodic["input_dft"][~periodic["valid"]]))
            ),
            "stochastic_input_min_excitation": float(
                np.min(np.abs(stochastic["input_dft"]))
            ),
        },
        "frequency": periodic["omega"],
        "periodic": periodic,
        "stochastic": stochastic,
    }


def make_figure(data: dict[str, np.ndarray], output_path: Path) -> None:
    """Plot the record and ETFE differences for periodic and stochastic inputs."""

    periodic = compute_etfe(data["u_periodic"], data["y_periodic"])
    stochastic = compute_etfe(data["u_stochastic"], data["y_stochastic"])
    truth = true_transfer_response(periodic["omega"])
    shown = 254
    figure, axes = plt.subplots(2, 2, figsize=(12, 8))
    axes[0, 0].step(
        np.arange(shown), data["u_periodic"][:shown], where="mid", label="periodic PRBS"
    )
    axes[0, 0].step(
        np.arange(shown), data["u_stochastic"][:shown], where="mid", label="stochastic binary"
    )
    axes[0, 0].set_title("Input records")
    axes[0, 0].set_xlabel("Sample $t$")
    axes[0, 0].set_ylabel("$u(t)$")
    axes[0, 0].legend()

    axes[0, 1].semilogy(
        periodic["omega"],
        np.maximum(np.abs(periodic["input_dft"]), 1e-12),
        label="periodic PRBS",
    )
    axes[0, 1].semilogy(
        stochastic["omega"],
        np.maximum(np.abs(stochastic["input_dft"]), 1e-12),
        label="stochastic binary",
    )
    axes[0, 1].set_title("Input Fourier-transform magnitudes")
    axes[0, 1].set_xlabel("Frequency $\\omega$ [rad/sample]")
    axes[0, 1].set_ylabel("$|U_N(\\omega)|$")
    axes[0, 1].legend()

    axes[1, 0].plot(
        periodic["omega"][periodic["valid"]],
        np.abs(periodic["etfe"][periodic["valid"]]),
        ".",
        label="periodic ETFE at excited bins",
    )
    axes[1, 0].plot(
        stochastic["omega"],
        np.abs(stochastic["etfe"]),
        color="tab:orange",
        alpha=0.55,
        linewidth=0.8,
        label="stochastic ETFE",
    )
    axes[1, 0].plot(
        periodic["omega"],
        np.abs(truth),
        color="black",
        linewidth=1.5,
        label="true magnitude",
    )
    axes[1, 0].set_title("ETFE availability and variability")
    axes[1, 0].set_xlabel("Frequency $\\omega$ [rad/sample]")
    axes[1, 0].set_ylabel("Magnitude")
    axes[1, 0].legend()

    axes[1, 1].plot(
        periodic["omega"][periodic["valid"]],
        np.abs(periodic["etfe"][periodic["valid"]] - truth[periodic["valid"]]),
        ".",
        label="periodic error",
    )
    axes[1, 1].plot(
        stochastic["omega"],
        np.abs(stochastic["etfe"] - truth),
        color="tab:orange",
        alpha=0.6,
        linewidth=0.8,
        label="stochastic error",
    )
    axes[1, 1].set_title("ETFE absolute error")
    axes[1, 1].set_xlabel("Frequency $\\omega$ [rad/sample]")
    axes[1, 1].set_ylabel("$|\\widehat G_N-G_0|$")
    axes[1, 1].legend()

    for axis in axes.flat:
        axis.grid(True, alpha=0.25)
    figure.suptitle("Chapter 6 Section 6.3: periodic versus stochastic excitation")
    figure.tight_layout()
    figure.savefig(output_path, dpi=180, bbox_inches="tight")
    plt.close(figure)


def run(data_dir: Path, output_dir: Path) -> dict[str, object]:
    """Run the experiment and save the figure and results."""

    data = load_npz(data_dir)
    analysis = analyze(data)
    periodic = analysis.pop("periodic")
    stochastic = analysis.pop("stochastic")
    analysis.pop("frequency")
    figure_dir = output_dir / "figures"
    figure_dir.mkdir(parents=True, exist_ok=True)
    figure_path = figure_dir / "etfe-periodic-and-stochastic-inputs.png"
    make_figure(data, figure_path)
    analysis["files"] = {
        "figure": repository_reference(figure_path),
        "dataset": repository_reference(data_dir),
    }
    save_json(output_dir / "results.json", analysis)
    return analysis


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-dir", type=Path, default=DEFAULT_DATA_DIR)
    parser.add_argument("--output-dir", type=Path, default=DEFAULT_OUTPUT_DIR)
    args = parser.parse_args()
    print(run(args.data_dir, args.output_dir))


if __name__ == "__main__":
    main()

