#!/usr/bin/env python3
"""Simulation 03: steady-state and time-varying Kalman predictors."""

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
    autocorrelation,
    load_npz,
    run_kalman_predictor,
    repository_reference,
    save_json,
    solve_steady_state_kalman,
)


DEFAULT_DATA_DIR = (
    REPOSITORY_ROOT
    / "datasets"
    / "ch04"
    / "synthetic"
    / "innovations-and-kalman-filter"
)
DEFAULT_OUTPUT_DIR = Path(__file__).resolve().parent
EVALUATION_START = 150


def analyze(data: dict[str, np.ndarray]) -> dict[str, object]:
    """Compute stationary and time-varying Kalman-filter diagnostics."""

    A = np.asarray(data["A"], dtype=float)
    B = np.asarray(data["B"], dtype=float)
    C = np.asarray(data["C"], dtype=float)
    Q = np.asarray(data["Q"], dtype=float)
    R = np.asarray(data["R"], dtype=float)
    R12 = np.asarray(data["R12"], dtype=float)
    P, K, riccati_iterations = solve_steady_state_kalman(
        A, C, Q, R, R12
    )
    steady = run_kalman_predictor(
        A,
        B,
        C,
        Q,
        R,
        data["u"],
        data["y"][:, None],
        np.zeros_like(P),
        steady_state_gain=K,
        cross_covariance=R12,
    )
    time_varying = run_kalman_predictor(
        A,
        B,
        C,
        Q,
        R,
        data["u"],
        data["y"][:, None],
        np.zeros_like(P),
        cross_covariance=R12,
    )
    innovation = steady["innovation"][:, 0]
    evaluation = slice(EVALUATION_START, None)
    innovation_covariance = C @ P @ C.T + R
    gain_numerator = A @ P @ C.T + R12
    riccati_residual = (
        P
        - (
            A @ P @ A.T
            + Q
            - gain_numerator
            @ np.linalg.inv(innovation_covariance)
            @ gain_numerator.T
        )
    )
    autocorrelation_values = autocorrelation(innovation[evaluation], 30)
    gain_difference = time_varying["gain"] - K[None, :, :]
    convergence_norm = np.linalg.norm(gain_difference, axis=(1, 2))
    return {
        "parameters": {
            "n_samples": int(len(data["y"])),
            "evaluation_start": EVALUATION_START,
            "riccati_iterations": riccati_iterations,
        },
        "verification": {
            "steady_state_gain": K.tolist(),
            "steady_state_covariance": P.tolist(),
            "riccati_residual_max_abs": float(
                np.max(np.abs(riccati_residual))
            ),
            "innovation_identity_max_abs_error": float(
                np.max(
                    np.abs(
                        innovation[evaluation]
                        - (
                            data["y"][evaluation]
                            - steady["output_prediction"][evaluation, 0]
                        )
                    )
                )
            ),
            "steady_state_innovation_variance": float(
                np.var(innovation[evaluation])
            ),
            "time_varying_gain_final_error": float(convergence_norm[-1]),
            "maximum_off_zero_innovation_autocorrelation": float(
                np.max(np.abs(autocorrelation_values[1:]))
            ),
            "innovation_autocorrelation": autocorrelation_values.tolist(),
        },
        "arrays": {
            "steady": steady,
            "time_varying": time_varying,
            "steady_gain": K,
            "steady_covariance": P,
        },
    }


def make_figure(
    data: dict[str, np.ndarray],
    analysis: dict[str, object],
    figure_path: Path,
) -> None:
    """Create the Kalman and innovations figure."""

    steady = analysis["arrays"]["steady"]
    time_varying = analysis["arrays"]["time_varying"]
    gain = np.asarray(analysis["arrays"]["steady_gain"])
    time = np.asarray(data["t"])
    n_plot = min(420, len(time))

    figure, axes = plt.subplots(2, 2, figsize=(12, 8), constrained_layout=True)
    axes[0, 0].plot(time[:n_plot], data["y"][:n_plot], color="black", label="measured y")
    axes[0, 0].plot(
        time[:n_plot],
        steady["output_prediction"][:n_plot, 0],
        "--",
        color="tab:blue",
        label="steady-state predictor",
    )
    axes[0, 0].plot(
        time[:n_plot],
        time_varying["output_prediction"][:n_plot, 0],
        color="tab:orange",
        alpha=0.8,
        label="time-varying predictor",
    )
    axes[0, 0].set_title("Measured output and Kalman predictions")
    axes[0, 0].set_xlabel("sample time")
    axes[0, 0].set_ylabel("amplitude")
    axes[0, 0].legend(fontsize=8)
    axes[0, 0].grid(alpha=0.25)

    gain_history = np.asarray(time_varying["gain"])[:, :, 0]
    axes[0, 1].plot(time, gain_history[:, 0], label=r"$K_1(t)$")
    axes[0, 1].plot(time, gain_history[:, 1], label=r"$K_2(t)$")
    axes[0, 1].axhline(gain[0, 0], color="tab:blue", linestyle="--")
    axes[0, 1].axhline(gain[1, 0], color="tab:orange", linestyle="--")
    axes[0, 1].set_title("Time-varying gain converges to K")
    axes[0, 1].set_xlabel("sample time")
    axes[0, 1].set_ylabel("gain")
    axes[0, 1].legend(fontsize=8)
    axes[0, 1].grid(alpha=0.25)

    end = min(EVALUATION_START + n_plot, len(time))
    axes[1, 0].plot(
        time[EVALUATION_START:end],
        steady["innovation"][EVALUATION_START:end, 0],
        color="tab:blue",
        label="steady-state innovation",
    )
    axes[1, 0].plot(
        time[EVALUATION_START:end],
        time_varying["innovation"][EVALUATION_START:end, 0],
        "--",
        color="tab:orange",
        label="time-varying innovation",
    )
    axes[1, 0].set_title("Innovation sequences after initialization")
    axes[1, 0].set_xlabel("sample time")
    axes[1, 0].set_ylabel("innovation")
    axes[1, 0].legend(fontsize=8)
    axes[1, 0].grid(alpha=0.25)

    autocorrelation_values = np.asarray(
        analysis["verification"]["innovation_autocorrelation"]
    )
    lags = np.arange(len(autocorrelation_values))
    axes[1, 1].stem(lags, autocorrelation_values, basefmt=" ")
    axes[1, 1].axhline(0.0, color="black", linewidth=0.8)
    axes[1, 1].set_title("Innovation autocorrelation")
    axes[1, 1].set_xlabel("lag")
    axes[1, 1].set_ylabel("normalized correlation")
    axes[1, 1].grid(alpha=0.25)

    figure.suptitle("Chapter 4 — Innovations and Kalman filtering")
    figure_path.parent.mkdir(parents=True, exist_ok=True)
    figure.savefig(figure_path, dpi=160)
    plt.close(figure)


def run_experiment(
    data_dir: Path = DEFAULT_DATA_DIR,
    output_dir: Path = DEFAULT_OUTPUT_DIR,
) -> dict[str, object]:
    """Load data, calculate Kalman diagnostics, plot, and save results."""

    data = load_npz(data_dir)
    analysis = analyze(data)
    figure_path = output_dir / "figures" / "innovations-and-kalman-filter.png"
    make_figure(data, analysis, figure_path)
    results = {
        "parameters": analysis["parameters"],
        "verification": analysis["verification"],
        "files": {
            "figure": repository_reference(figure_path),
            "dataset": repository_reference(data_dir),
        },
    }
    save_json(output_dir / "results.json", results)
    return results


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Run Chapter 4 Simulation 03."
    )
    parser.add_argument("--data-dir", type=Path, default=DEFAULT_DATA_DIR)
    parser.add_argument("--output-dir", type=Path, default=DEFAULT_OUTPUT_DIR)
    args = parser.parse_args()
    results = run_experiment(args.data_dir, args.output_dir)
    print(results["verification"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
