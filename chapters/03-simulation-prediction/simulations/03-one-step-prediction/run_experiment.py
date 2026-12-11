#!/usr/bin/env python3
"""Simulation 03: one-step input-output prediction."""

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
    one_step_predictor,
    repository_reference,
    save_json,
)


DEFAULT_DATA_DIR = (
    REPOSITORY_ROOT
    / "datasets"
    / "ch03"
    / "synthetic"
    / "one-step-prediction"
)
DEFAULT_OUTPUT_DIR = Path(__file__).resolve().parent


def analyze(data: dict[str, np.ndarray]) -> dict[str, object]:
    """Verify equation (3.20), equation (3.25), and causality."""

    clean = np.asarray(data["y_clean"], dtype=float)
    measured = np.asarray(data["y"], dtype=float)
    innovation = np.asarray(data["e"], dtype=float)
    noise_pole = float(np.asarray(data["h_pole"]).item())
    prediction = one_step_predictor(clean, measured, noise_pole)
    error = measured - prediction
    evaluation = slice(1, None)

    future_perturbed = measured.copy()
    check_index = min(300, len(measured) - 2)
    future_perturbed[check_index + 1] += 10.0
    perturbed_prediction = one_step_predictor(
        clean, future_perturbed, noise_pole
    )
    causality_difference = np.max(
        np.abs(
            perturbed_prediction[: check_index + 1]
            - prediction[: check_index + 1]
        )
    )
    error_past_output_correlation = float(
        np.corrcoef(error[1:], measured[:-1])[0, 1]
    )
    return {
        "parameters": {
            "n_samples": int(len(measured)),
            "noise_pole": noise_pole,
            "causality_check_index": check_index,
        },
        "verification": {
            "innovation_identity_max_abs_error": float(
                np.max(np.abs(error[evaluation] - innovation[evaluation]))
            ),
            "innovation_identity_rmse": float(
                np.sqrt(np.mean((error[evaluation] - innovation[evaluation]) ** 2))
            ),
            "prediction_error_variance": float(np.var(error[evaluation])),
            "innovation_variance": float(np.var(innovation[evaluation])),
            "error_past_output_correlation": error_past_output_correlation,
            "future-output-causality_difference": float(causality_difference),
        },
    }


def make_figure(
    data: dict[str, np.ndarray],
    figure_path: Path,
) -> None:
    """Create the one-step prediction figure."""

    time = np.asarray(data["t"], dtype=float)
    clean = np.asarray(data["y_clean"], dtype=float)
    measured = np.asarray(data["y"], dtype=float)
    innovation = np.asarray(data["e"], dtype=float)
    noise_pole = float(np.asarray(data["h_pole"]).item())
    prediction = one_step_predictor(clean, measured, noise_pole)
    error = measured - prediction
    n_plot = min(500, len(time))

    figure, axes = plt.subplots(2, 2, figsize=(12, 8), constrained_layout=True)
    axes[0, 0].plot(time[:n_plot], measured[:n_plot], label=r"$y(t)$", color="black")
    axes[0, 0].plot(
        time[:n_plot], clean[:n_plot], "--", label=r"$G(q)u(t)$", color="tab:blue"
    )
    axes[0, 0].plot(
        time[:n_plot], prediction[:n_plot], label=r"$\widehat y(t|t-1)$", color="tab:orange"
    )
    axes[0, 0].set_title("Measured output and one-step predictor")
    axes[0, 0].set_xlabel("sample time")
    axes[0, 0].set_ylabel("amplitude")
    axes[0, 0].legend(fontsize=8)
    axes[0, 0].grid(alpha=0.25)

    axes[0, 1].plot(
        time[:n_plot], error[:n_plot], label=r"prediction error $\varepsilon(t)$"
    )
    axes[0, 1].plot(
        time[:n_plot], innovation[:n_plot], "--", label=r"innovation $e(t)$"
    )
    axes[0, 1].set_title("Equation (3.25): error equals innovation")
    axes[0, 1].set_xlabel("sample time")
    axes[0, 1].set_ylabel("amplitude")
    axes[0, 1].legend(fontsize=8)
    axes[0, 1].grid(alpha=0.25)

    axes[1, 0].scatter(
        innovation[1:], error[1:], s=5, alpha=0.25, color="tab:purple"
    )
    limits = np.array([np.min(innovation[1:]), np.max(innovation[1:])])
    axes[1, 0].plot(limits, limits, "--", color="black", label=r"$\varepsilon=e$")
    axes[1, 0].set_title("Prediction error versus innovation")
    axes[1, 0].set_xlabel(r"innovation $e(t)$")
    axes[1, 0].set_ylabel(r"error $\varepsilon(t)$")
    axes[1, 0].legend(fontsize=8)
    axes[1, 0].grid(alpha=0.25)

    axes[1, 1].plot(time[:n_plot], measured[:n_plot], color="tab:gray", alpha=0.7)
    check_index = min(300, len(time) - 2)
    axes[1, 1].axvline(time[check_index], color="tab:red", linestyle="--")
    axes[1, 1].axvline(time[check_index + 1], color="tab:orange", linestyle=":")
    axes[1, 1].text(
        0.02,
        0.92,
        "future sample changed\nprevious prediction unchanged",
        transform=axes[1, 1].transAxes,
        fontsize=9,
        va="top",
    )
    axes[1, 1].set_title("Causality test")
    axes[1, 1].set_xlabel("sample time")
    axes[1, 1].set_ylabel(r"$y(t)$")
    axes[1, 1].grid(alpha=0.25)

    figure.suptitle("Chapter 3 — One-step input-output prediction")
    figure_path.parent.mkdir(parents=True, exist_ok=True)
    figure.savefig(figure_path, dpi=160)
    plt.close(figure)


def run_experiment(
    data_dir: Path = DEFAULT_DATA_DIR,
    output_dir: Path = DEFAULT_OUTPUT_DIR,
) -> dict[str, object]:
    """Load data, calculate predictions, plot, and save results."""

    data = load_npz(data_dir)
    results = analyze(data)
    figure_path = output_dir / "figures" / "one-step-prediction.png"
    make_figure(data, figure_path)
    results["files"] = {
        "figure": repository_reference(figure_path),
        "dataset": repository_reference(data_dir),
    }
    save_json(output_dir / "results.json", results)
    return results


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Run Chapter 3 Simulation 03."
    )
    parser.add_argument("--data-dir", type=Path, default=DEFAULT_DATA_DIR)
    parser.add_argument("--output-dir", type=Path, default=DEFAULT_OUTPUT_DIR)
    args = parser.parse_args()
    results = run_experiment(args.data_dir, args.output_dir)
    print(results["verification"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
