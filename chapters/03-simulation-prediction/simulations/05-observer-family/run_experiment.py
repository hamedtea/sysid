#!/usr/bin/env python3
"""Simulation 05: convolution, recursive, and W(q) observers."""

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
    convolution_observer,
    load_npz,
    observer_family_prediction,
    repository_reference,
    recursive_observer,
    save_json,
)


DEFAULT_DATA_DIR = (
    REPOSITORY_ROOT
    / "datasets"
    / "ch03"
    / "synthetic"
    / "observer-family"
)
DEFAULT_OUTPUT_DIR = Path(__file__).resolve().parent


def analyze(data: dict[str, np.ndarray]) -> dict[str, object]:
    """Quantify observer transients and measurement-noise filtering."""

    input_signal = np.asarray(data["u"], dtype=float)
    clean = np.asarray(data["y_clean"], dtype=float)
    measured = np.asarray(data["y_measured"], dtype=float)
    gain = float(np.asarray(data["g_gain"]).item())
    pole = float(np.asarray(data["g_pole"]).item())
    disturbance = np.asarray(data["v"], dtype=float)
    convolution = convolution_observer(input_signal, gain, pole)
    recursive = recursive_observer(input_signal, measured, gain, pole)
    rhos = np.asarray(data["rho_values"], dtype=float)

    convolution_error = convolution - clean
    recursive_error = recursive - clean
    family_rows: list[dict[str, float]] = []
    family_identity_errors: list[float] = []
    for rho in rhos:
        prediction = observer_family_prediction(clean, measured, float(rho))
        error = measured - prediction
        expected_error = disturbance - float(rho) * np.r_[0.0, disturbance[:-1]]
        family_identity_errors.append(
            float(np.max(np.abs(error - expected_error)))
        )
        family_rows.append(
            {
                "rho": float(rho),
                "error_variance_after_transient": float(np.var(error[100:])),
                "error_rms_after_transient": float(
                    np.sqrt(np.mean(error[100:] ** 2))
                ),
                "initial_condition_rms": float(
                    np.sqrt(np.mean(convolution_error[:100] ** 2))
                ),
            }
        )
    return {
        "parameters": {
            "n_samples": int(len(clean)),
            "rho_values": [float(rho) for rho in rhos],
        },
        "observer_errors": {
            "convolution_initial_rms": float(
                np.sqrt(np.mean(convolution_error[:100] ** 2))
            ),
            "convolution_tail_rms": float(
                np.sqrt(np.mean(convolution_error[-100:] ** 2))
            ),
            "recursive_rms_after_transient": float(
                np.sqrt(np.mean(recursive_error[100:] ** 2))
            ),
        },
        "W_family": family_rows,
        "verification": {
            "family_error_filter_identity_max_abs_error": max(
                family_identity_errors
            ),
            "convolution_tail_smaller_than_initial": bool(
                np.sqrt(np.mean(convolution_error[-100:] ** 2))
                < np.sqrt(np.mean(convolution_error[:100] ** 2))
            ),
        },
    }


def make_figure(
    data: dict[str, np.ndarray],
    figure_path: Path,
) -> None:
    """Create the observer-family comparison figure."""

    time = np.asarray(data["t"], dtype=float)
    clean = np.asarray(data["y_clean"], dtype=float)
    measured = np.asarray(data["y_measured"], dtype=float)
    input_signal = np.asarray(data["u"], dtype=float)
    gain = float(np.asarray(data["g_gain"]).item())
    pole = float(np.asarray(data["g_pole"]).item())
    rhos = np.asarray(data["rho_values"], dtype=float)
    convolution = convolution_observer(input_signal, gain, pole)
    recursive = recursive_observer(input_signal, measured, gain, pole)
    family = np.vstack(
        [observer_family_prediction(clean, measured, float(rho)) for rho in rhos]
    )
    n_plot = min(500, len(time))

    figure, axes = plt.subplots(2, 2, figsize=(12, 8), constrained_layout=True)
    axes[0, 0].plot(time[:n_plot], clean[:n_plot], label=r"true $y^D(t)$", color="black")
    axes[0, 0].plot(
        time[:n_plot], measured[:n_plot], label=r"measured $y(t)$", color="tab:gray", alpha=0.65
    )
    axes[0, 0].plot(
        time[:n_plot], convolution[:n_plot], label="convolution observer", color="tab:blue"
    )
    axes[0, 0].plot(
        time[:n_plot], recursive[:n_plot], label="recursive observer", color="tab:orange"
    )
    axes[0, 0].set_title("Deterministic model and two observers")
    axes[0, 0].set_xlabel("sample time")
    axes[0, 0].set_ylabel("output")
    axes[0, 0].legend(fontsize=8)
    axes[0, 0].grid(alpha=0.25)

    axes[0, 1].plot(
        time[:n_plot], convolution[:n_plot] - clean[:n_plot], label="convolution error"
    )
    axes[0, 1].plot(
        time[:n_plot], recursive[:n_plot] - clean[:n_plot], label="recursive error"
    )
    axes[0, 1].set_title("Initial-condition and measurement effects")
    axes[0, 1].set_xlabel("sample time")
    axes[0, 1].set_ylabel("estimate minus clean output")
    axes[0, 1].legend(fontsize=8)
    axes[0, 1].grid(alpha=0.25)

    for rho, prediction in zip(rhos, family):
        axes[1, 0].plot(
            time[:n_plot], prediction[:n_plot], label=fr"$\rho={rho:g}$"
        )
    axes[1, 0].plot(
        time[:n_plot], clean[:n_plot], "k--", linewidth=1.5, label=r"$G(q)u(t)$"
    )
    axes[1, 0].set_title(r"Observer family $W(q)=1-\rho q^{-1}$")
    axes[1, 0].set_xlabel("sample time")
    axes[1, 0].set_ylabel("predicted output")
    axes[1, 0].legend(fontsize=8)
    axes[1, 0].grid(alpha=0.25)

    variances = [
        np.var(measured[100:] - prediction[100:])
        for prediction in family
    ]
    axes[1, 1].plot(rhos, variances, "o-", color="tab:purple")
    axes[1, 1].axvline(0.7, color="tab:red", linestyle="--", label=r"$\rho=0.7$")
    axes[1, 1].set_title("Measurement-error variance after transient")
    axes[1, 1].set_xlabel(r"$\rho$ in $W(q)=1-\rho q^{-1}$")
    axes[1, 1].set_ylabel(r"variance of $y-\widehat y$")
    axes[1, 1].legend(fontsize=8)
    axes[1, 1].grid(alpha=0.25)

    figure.suptitle("Chapter 3 — Family of observers and predictors")
    figure_path.parent.mkdir(parents=True, exist_ok=True)
    figure.savefig(figure_path, dpi=160)
    plt.close(figure)


def run_experiment(
    data_dir: Path = DEFAULT_DATA_DIR,
    output_dir: Path = DEFAULT_OUTPUT_DIR,
) -> dict[str, object]:
    """Load data, analyze observers, plot, and save results."""

    data = load_npz(data_dir)
    results = analyze(data)
    figure_path = output_dir / "figures" / "observer-family.png"
    make_figure(data, figure_path)
    results["files"] = {
        "figure": repository_reference(figure_path),
        "dataset": repository_reference(data_dir),
    }
    save_json(output_dir / "results.json", results)
    return results


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Run Chapter 3 Simulation 05."
    )
    parser.add_argument("--data-dir", type=Path, default=DEFAULT_DATA_DIR)
    parser.add_argument("--output-dir", type=Path, default=DEFAULT_OUTPUT_DIR)
    args = parser.parse_args()
    results = run_experiment(args.data_dir, args.output_dir)
    print(results["verification"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
