#!/usr/bin/env python3
"""Simulation 04: k-step prediction and future innovations."""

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
    k_step_predictor,
    load_npz,
    repository_reference,
    save_json,
)


DEFAULT_DATA_DIR = (
    REPOSITORY_ROOT
    / "datasets"
    / "ch03"
    / "synthetic"
    / "k-step-prediction"
)
DEFAULT_OUTPUT_DIR = Path(__file__).resolve().parent
DEFAULT_HORIZONS = (1, 2, 5, 10)


def analyze(data: dict[str, np.ndarray]) -> dict[str, object]:
    """Calculate empirical and theoretical k-step error variances."""

    clean = np.asarray(data["y_clean"], dtype=float)
    disturbance = np.asarray(data["v"], dtype=float)
    measured = np.asarray(data["y"], dtype=float)
    noise_pole = float(np.asarray(data["h_pole"]).item())
    noise_variance = float(np.asarray(data["noise_variance"]).item())
    variance_rows: list[dict[str, float | int]] = []
    identity_errors: list[float] = []
    for horizon in DEFAULT_HORIZONS:
        prediction = k_step_predictor(
            clean, disturbance, noise_pole, horizon
        )
        actual = measured[horizon:]
        error = actual - prediction
        evaluation = error[100:]
        theoretical = noise_variance * sum(
            noise_pole ** (2 * index) for index in range(horizon)
        )
        future_error = (
            disturbance[horizon:]
            - noise_pole**horizon * disturbance[:-horizon]
        )
        identity_errors.append(float(np.max(np.abs(error - future_error))))
        variance_rows.append(
            {
                "horizon": horizon,
                "empirical_error_variance": float(np.var(evaluation)),
                "theoretical_error_variance": float(theoretical),
                "relative_variance_error": float(
                    abs(np.var(evaluation) - theoretical) / theoretical
                ),
            }
        )
    return {
        "parameters": {
            "n_samples": int(len(measured)),
            "horizons": list(DEFAULT_HORIZONS),
            "noise_pole": noise_pole,
            "noise_variance": noise_variance,
        },
        "error_variance": variance_rows,
        "verification": {
            "future_innovation_identity_max_abs_error": max(identity_errors),
            "variance_increases_with_horizon": all(
                variance_rows[index]["empirical_error_variance"]
                <= variance_rows[index + 1]["empirical_error_variance"]
                for index in range(len(variance_rows) - 1)
            ),
        },
    }


def make_figure(
    data: dict[str, np.ndarray],
    figure_path: Path,
) -> None:
    """Create the k-step prediction figure."""

    time = np.asarray(data["t"], dtype=float)
    clean = np.asarray(data["y_clean"], dtype=float)
    disturbance = np.asarray(data["v"], dtype=float)
    measured = np.asarray(data["y"], dtype=float)
    noise_pole = float(np.asarray(data["h_pole"]).item())
    noise_variance = float(np.asarray(data["noise_variance"]).item())
    n_plot = 500

    figure, axes = plt.subplots(2, 2, figsize=(12, 8), constrained_layout=True)
    horizon = 1
    prediction = k_step_predictor(clean, disturbance, noise_pole, horizon)
    axes[0, 0].plot(
        time[horizon : horizon + n_plot],
        measured[horizon : horizon + n_plot],
        label=r"actual $y(t+1)$",
        color="black",
    )
    axes[0, 0].plot(
        time[horizon : horizon + n_plot],
        prediction[:n_plot],
        label=r"$\widehat y(t+1|t)$",
        color="tab:orange",
    )
    axes[0, 0].set_title("One-step member of the k-step family")
    axes[0, 0].set_xlabel("target sample time")
    axes[0, 0].set_ylabel("amplitude")
    axes[0, 0].legend(fontsize=8)
    axes[0, 0].grid(alpha=0.25)

    empirical = []
    theoretical = []
    for current_horizon in DEFAULT_HORIZONS:
        error = measured[current_horizon:] - k_step_predictor(
            clean, disturbance, noise_pole, current_horizon
        )
        empirical.append(np.var(error[100:]))
        theoretical.append(
            noise_variance
            * sum(
                noise_pole ** (2 * index)
                for index in range(current_horizon)
            )
        )
    axes[0, 1].plot(
        DEFAULT_HORIZONS, empirical, "o-", label="empirical", color="tab:blue"
    )
    axes[0, 1].plot(
        DEFAULT_HORIZONS,
        theoretical,
        "s--",
        label="future-innovation theory",
        color="tab:red",
    )
    axes[0, 1].set_title("Prediction-error variance")
    axes[0, 1].set_xlabel("horizon $k$")
    axes[0, 1].set_ylabel("variance")
    axes[0, 1].set_xticks(DEFAULT_HORIZONS)
    axes[0, 1].legend(fontsize=8)
    axes[0, 1].grid(alpha=0.25)

    selected_horizon = 10
    selected_error = measured[selected_horizon:] - k_step_predictor(
        clean, disturbance, noise_pole, selected_horizon
    )
    selected_future_error = (
        disturbance[selected_horizon:]
        - noise_pole**selected_horizon * disturbance[:-selected_horizon]
    )
    axes[1, 0].plot(
        time[selected_horizon : selected_horizon + n_plot],
        selected_error[:n_plot],
        label=r"prediction error",
    )
    axes[1, 0].plot(
        time[selected_horizon : selected_horizon + n_plot],
        selected_future_error[:n_plot],
        "--",
        label="future innovations",
    )
    axes[1, 0].set_title("Irreducible future-innovation contribution")
    axes[1, 0].set_xlabel("target sample time")
    axes[1, 0].set_ylabel("amplitude")
    axes[1, 0].legend(fontsize=8)
    axes[1, 0].grid(alpha=0.25)

    axes[1, 1].hist(
        selected_error[100:], bins=45, density=True, alpha=0.7, color="tab:purple"
    )
    axes[1, 1].set_title("Distribution of the $k=10$ prediction error")
    axes[1, 1].set_xlabel("error")
    axes[1, 1].set_ylabel("density")
    axes[1, 1].grid(alpha=0.25)

    figure.suptitle("Chapter 3 — k-step prediction")
    figure_path.parent.mkdir(parents=True, exist_ok=True)
    figure.savefig(figure_path, dpi=160)
    plt.close(figure)


def run_experiment(
    data_dir: Path = DEFAULT_DATA_DIR,
    output_dir: Path = DEFAULT_OUTPUT_DIR,
) -> dict[str, object]:
    """Load data, analyze horizons, plot, and save results."""

    data = load_npz(data_dir)
    results = analyze(data)
    figure_path = output_dir / "figures" / "k-step-prediction.png"
    make_figure(data, figure_path)
    results["files"] = {
        "figure": repository_reference(figure_path),
        "dataset": repository_reference(data_dir),
    }
    save_json(output_dir / "results.json", results)
    return results


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Run Chapter 3 Simulation 04."
    )
    parser.add_argument("--data-dir", type=Path, default=DEFAULT_DATA_DIR)
    parser.add_argument("--output-dir", type=Path, default=DEFAULT_OUTPUT_DIR)
    args = parser.parse_args()
    results = run_experiment(args.data_dir, args.output_dir)
    print(results["verification"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
