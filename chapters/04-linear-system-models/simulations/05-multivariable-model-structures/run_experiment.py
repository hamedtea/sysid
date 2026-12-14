#!/usr/bin/env python3
"""Simulation 05: multivariable ARX and state-space structure checks."""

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
    block_hankel,
    controllability_matrix,
    load_npz,
    observability_matrix,
    repository_reference,
    save_json,
)


DEFAULT_DATA_DIR = (
    REPOSITORY_ROOT
    / "datasets"
    / "ch04"
    / "synthetic"
    / "multivariable-model-structures"
)
DEFAULT_OUTPUT_DIR = Path(__file__).resolve().parent
EVALUATION_START = 100


def estimate_matrix_regression(
    input_signal: np.ndarray,
    output_signal: np.ndarray,
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Estimate Theta from y(t)=Theta[-y(t-1);u(t-1)]+e(t)."""

    regressors = np.column_stack(
        (-output_signal[:-1], input_signal[:-1])
    )
    observations = output_signal[1:]
    theta_hat = np.linalg.lstsq(regressors, observations, rcond=None)[0].T
    predicted = np.zeros_like(output_signal)
    predicted[1:] = regressors @ theta_hat.T
    residual = output_signal - predicted
    return theta_hat, predicted, residual


def analyze(data: dict[str, np.ndarray]) -> dict[str, object]:
    """Estimate the MIMO coefficients and compute structural ranks."""

    theta_hat, prediction, residual = estimate_matrix_regression(
        data["u"], data["y"]
    )
    theta_true = np.hstack((data["A1"], data["B1"]))
    evaluation = slice(EVALUATION_START, None)
    state_transition = np.asarray(data["A_state"])
    input_matrix = np.asarray(data["B1"])
    output_matrix = np.asarray(data["C"])
    controllability = controllability_matrix(state_transition, input_matrix)
    observability = observability_matrix(state_transition, output_matrix)
    markov_blocks = [
        block for block in np.asarray(data["markov_blocks"])
    ]
    hankel = block_hankel(markov_blocks, rows=2, columns=3)
    return {
        "parameters": {
            "n_samples": int(len(data["u"])),
            "evaluation_start": EVALUATION_START,
            "n_outputs": int(data["y"].shape[1]),
            "n_inputs": 1,
        },
        "verification": {
            "true_parameter_matrix": theta_true.tolist(),
            "estimated_parameter_matrix": theta_hat.tolist(),
            "parameter_rmse": float(
                np.sqrt(np.mean((theta_hat - theta_true) ** 2))
            ),
            "one_step_prediction_rmse": float(
                np.sqrt(np.mean(residual[evaluation] ** 2))
            ),
            "residual_covariance": np.cov(
                residual[evaluation].T, bias=True
            ).tolist(),
            "controllability_rank": int(np.linalg.matrix_rank(controllability)),
            "observability_rank": int(np.linalg.matrix_rank(observability)),
            "block_hankel_rank": int(np.linalg.matrix_rank(hankel)),
            "block_hankel_singular_values": np.linalg.svd(
                hankel, compute_uv=False
            ).tolist(),
        },
        "arrays": {
            "prediction": prediction,
            "residual": residual,
            "theta_hat": theta_hat,
            "theta_true": theta_true,
            "controllability": controllability,
            "observability": observability,
            "hankel": hankel,
        },
    }


def make_figure(
    data: dict[str, np.ndarray],
    analysis: dict[str, object],
    figure_path: Path,
) -> None:
    """Create the multivariable model-structure figure."""

    arrays = analysis["arrays"]
    time = np.asarray(data["t"])
    prediction = np.asarray(arrays["prediction"])
    residual = np.asarray(arrays["residual"])
    theta_true = np.asarray(arrays["theta_true"])
    theta_hat = np.asarray(arrays["theta_hat"])
    n_plot = min(420, len(time))

    figure, axes = plt.subplots(2, 2, figsize=(12, 8), constrained_layout=True)
    axes[0, 0].plot(
        time[:n_plot],
        data["y"][:n_plot, 0],
        color="black",
        label=r"$y_1(t)$",
    )
    axes[0, 0].plot(
        time[:n_plot],
        data["y"][:n_plot, 1],
        color="tab:blue",
        label=r"$y_2(t)$",
    )
    axes[0, 0].plot(
        time[:n_plot],
        prediction[:n_plot, 0],
        "--",
        color="tab:orange",
        label=r"$\widehat y_1(t)$",
    )
    axes[0, 0].plot(
        time[:n_plot],
        prediction[:n_plot, 1],
        "--",
        color="tab:green",
        label=r"$\widehat y_2(t)$",
    )
    axes[0, 0].set_title("MIMO measured outputs and predictions")
    axes[0, 0].set_xlabel("sample time")
    axes[0, 0].set_ylabel("amplitude")
    axes[0, 0].legend(fontsize=8, ncol=2)
    axes[0, 0].grid(alpha=0.25)

    flat_true = theta_true.ravel()
    flat_hat = theta_hat.ravel()
    positions = np.arange(len(flat_true))
    width = 0.38
    axes[0, 1].bar(
        positions - width / 2,
        flat_true,
        width,
        label="true",
        color="tab:blue",
    )
    axes[0, 1].bar(
        positions + width / 2,
        flat_hat,
        width,
        label="least squares",
        color="tab:orange",
    )
    axes[0, 1].set_title("Matrix-regression coefficients")
    axes[0, 1].set_xlabel("flattened coefficient index")
    axes[0, 1].set_ylabel("value")
    axes[0, 1].legend(fontsize=8)
    axes[0, 1].grid(alpha=0.25, axis="y")

    end = min(EVALUATION_START + n_plot, len(time))
    axes[1, 0].plot(
        time[EVALUATION_START:end],
        residual[EVALUATION_START:end, 0],
        label=r"$e_1(t)$",
    )
    axes[1, 0].plot(
        time[EVALUATION_START:end],
        residual[EVALUATION_START:end, 1],
        label=r"$e_2(t)$",
    )
    axes[1, 0].set_title("MIMO regression residuals")
    axes[1, 0].set_xlabel("sample time")
    axes[1, 0].set_ylabel("residual")
    axes[1, 0].legend(fontsize=8)
    axes[1, 0].grid(alpha=0.25)

    singular_values = np.asarray(
        analysis["verification"]["block_hankel_singular_values"]
    )
    axes[1, 1].semilogy(
        np.arange(1, len(singular_values) + 1),
        singular_values,
        "o-",
        color="tab:purple",
    )
    axes[1, 1].set_title("Block-Hankel singular values")
    axes[1, 1].set_xlabel("index")
    axes[1, 1].set_ylabel("singular value, log scale")
    axes[1, 1].grid(alpha=0.25, which="both")

    figure.suptitle("Chapter 4 — Multivariable model structures")
    figure_path.parent.mkdir(parents=True, exist_ok=True)
    figure.savefig(figure_path, dpi=160)
    plt.close(figure)


def run_experiment(
    data_dir: Path = DEFAULT_DATA_DIR,
    output_dir: Path = DEFAULT_OUTPUT_DIR,
) -> dict[str, object]:
    """Load data, estimate the MIMO model, plot, and save results."""

    data = load_npz(data_dir)
    analysis = analyze(data)
    figure_path = output_dir / "figures" / "multivariable-model-structures.png"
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
        description="Run Chapter 4 Simulation 05."
    )
    parser.add_argument("--data-dir", type=Path, default=DEFAULT_DATA_DIR)
    parser.add_argument("--output-dir", type=Path, default=DEFAULT_OUTPUT_DIR)
    args = parser.parse_args()
    results = run_experiment(args.data_dir, args.output_dir)
    print(results["verification"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
