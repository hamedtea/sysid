#!/usr/bin/env python3
"""Simulation 01: transfer-function model structures and predictors."""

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
    general_predictor,
    load_npz,
    rational_frequency_response,
    repository_reference,
    save_json,
)


DEFAULT_DATA_DIR = (
    REPOSITORY_ROOT
    / "datasets"
    / "ch04"
    / "synthetic"
    / "model-structures-and-predictors"
)
DEFAULT_OUTPUT_DIR = Path(__file__).resolve().parent
EVALUATION_START = 100


MODEL_STRUCTURES: dict[str, dict[str, np.ndarray]] = {
    "ARX": {
        "A": np.array([1.0, -0.65]),
        "B": np.array([0.0, 0.8]),
        "C": np.array([1.0]),
        "D": np.array([1.0]),
        "F": np.array([1.0]),
    },
    "ARMAX": {
        "A": np.array([1.0, -0.65]),
        "B": np.array([0.0, 0.8]),
        "C": np.array([1.0, 0.25]),
        "D": np.array([1.0]),
        "F": np.array([1.0]),
    },
    "OE": {
        "A": np.array([1.0]),
        "B": np.array([0.0, 0.8]),
        "C": np.array([1.0]),
        "D": np.array([1.0]),
        "F": np.array([1.0, -0.65]),
    },
    "Box-Jenkins": {
        "A": np.array([1.0]),
        "B": np.array([0.0, 0.8]),
        "C": np.array([1.0, 0.25]),
        "D": np.array([1.0, -0.55]),
        "F": np.array([1.0, -0.65]),
    },
}


def candidate_transfer_function(
    structure: dict[str, np.ndarray],
) -> tuple[np.ndarray, np.ndarray]:
    """Return numerator and denominator of G=B/(AF)."""

    numerator = structure["B"]
    denominator = np.convolve(structure["A"], structure["F"])
    return numerator, denominator


def analyze(data: dict[str, np.ndarray]) -> dict[str, object]:
    """Calculate predictions and model-structure comparison metrics."""

    u = np.asarray(data["u"], dtype=float)
    y = np.asarray(data["y"], dtype=float)
    innovation = np.asarray(data["e"], dtype=float)
    predictions: dict[str, np.ndarray] = {}
    metrics: dict[str, dict[str, float]] = {}
    evaluation = slice(EVALUATION_START, None)

    for name, structure in MODEL_STRUCTURES.items():
        prediction = general_predictor(
            u,
            y,
            structure["A"],
            structure["B"],
            structure["C"],
            structure["D"],
            structure["F"],
        )
        error = y - prediction
        predictions[name] = prediction
        error_evaluation = error[evaluation]
        innovation_evaluation = innovation[evaluation]
        metrics[name] = {
            "prediction_error_rmse": float(
                np.sqrt(np.mean(error_evaluation**2))
            ),
            "prediction_error_variance": float(np.var(error_evaluation)),
            "error_innovation_correlation": float(
                np.corrcoef(error_evaluation, innovation_evaluation)[0, 1]
            ),
        }

    reference_error = y - predictions["Box-Jenkins"]
    return {
        "parameters": {
            "n_samples": int(len(y)),
            "evaluation_start": EVALUATION_START,
            "models": list(MODEL_STRUCTURES),
        },
        "verification": {
            "box_jenkins_innovation_max_abs_error": float(
                np.max(np.abs(reference_error[evaluation] - innovation[evaluation]))
            ),
            "box_jenkins_innovation_rmse": float(
                np.sqrt(
                    np.mean(
                        (reference_error[evaluation] - innovation[evaluation]) ** 2
                    )
                )
            ),
            "prediction_error_variance": metrics,
        },
        "predictions": predictions,
    }


def make_figure(
    data: dict[str, np.ndarray],
    predictions: dict[str, np.ndarray],
    figure_path: Path,
) -> None:
    """Create the model-structure comparison figure."""

    time = np.asarray(data["t"], dtype=float)
    y = np.asarray(data["y"], dtype=float)
    y_clean = np.asarray(data["y_clean"], dtype=float)
    innovation = np.asarray(data["e"], dtype=float)
    n_plot = min(360, len(time))
    evaluation = slice(EVALUATION_START, None)
    colors = {
        "ARX": "tab:blue",
        "ARMAX": "tab:orange",
        "OE": "tab:green",
        "Box-Jenkins": "tab:red",
    }

    figure, axes = plt.subplots(2, 2, figsize=(13, 8), constrained_layout=True)
    axes[0, 0].plot(time[:n_plot], y[:n_plot], color="black", label=r"$y(t)$")
    axes[0, 0].plot(
        time[:n_plot],
        y_clean[:n_plot],
        "--",
        color="gray",
        label=r"$G(q)u(t)$",
    )
    for name, prediction in predictions.items():
        axes[0, 0].plot(
            time[:n_plot],
            prediction[:n_plot],
            color=colors[name],
            alpha=0.8,
            label=rf"$\widehat y_{{{name}}}$",
        )
    axes[0, 0].set_title("Measured output and candidate predictors")
    axes[0, 0].set_xlabel("sample time")
    axes[0, 0].set_ylabel("amplitude")
    axes[0, 0].legend(fontsize=7, ncol=2)
    axes[0, 0].grid(alpha=0.25)

    variances = [
        float(np.var((y - predictions[name])[evaluation]))
        for name in MODEL_STRUCTURES
    ]
    axes[0, 1].bar(list(MODEL_STRUCTURES), variances, color=list(colors.values()))
    axes[0, 1].axhline(
        float(np.var(innovation[evaluation])),
        color="black",
        linestyle="--",
        label="innovation variance",
    )
    axes[0, 1].set_title("Prediction-error variance")
    axes[0, 1].set_ylabel("variance")
    axes[0, 1].tick_params(axis="x", rotation=25)
    axes[0, 1].legend(fontsize=8)
    axes[0, 1].grid(alpha=0.25, axis="y")

    reference_error = y - predictions["Box-Jenkins"]
    end = min(EVALUATION_START + n_plot, len(time))
    axes[1, 0].plot(
        time[EVALUATION_START:end],
        innovation[EVALUATION_START:end],
        color="black",
        label=r"$e(t)$",
    )
    axes[1, 0].plot(
        time[EVALUATION_START:end],
        reference_error[EVALUATION_START:end],
        "--",
        color="tab:red",
        label=r"$y(t)-\widehat y_{\mathrm{BJ}}(t|t-1)$",
    )
    axes[1, 0].set_title("Reference predictor error equals innovation")
    axes[1, 0].set_xlabel("sample time")
    axes[1, 0].set_ylabel("amplitude")
    axes[1, 0].legend(fontsize=8)
    axes[1, 0].grid(alpha=0.25)

    omega = np.linspace(0.0, np.pi, 500)
    for name, structure in MODEL_STRUCTURES.items():
        numerator, denominator = candidate_transfer_function(structure)
        response = rational_frequency_response(numerator, denominator, omega)
        axes[1, 1].plot(omega, np.abs(response), color=colors[name], label=name)
    axes[1, 1].set_title("Candidate input-output frequency responses")
    axes[1, 1].set_xlabel(r"$\omega$")
    axes[1, 1].set_ylabel(r"$|G(e^{\mathrm{i}\omega})|$")
    axes[1, 1].legend(fontsize=8)
    axes[1, 1].grid(alpha=0.25)

    figure.suptitle("Chapter 4 — Model structures and predictors")
    figure_path.parent.mkdir(parents=True, exist_ok=True)
    figure.savefig(figure_path, dpi=160)
    plt.close(figure)


def run_experiment(
    data_dir: Path = DEFAULT_DATA_DIR,
    output_dir: Path = DEFAULT_OUTPUT_DIR,
) -> dict[str, object]:
    """Load data, calculate predictions, plot, and save results."""

    data = load_npz(data_dir)
    analysis = analyze(data)
    figure_path = output_dir / "figures" / "model-structures-and-predictors.png"
    make_figure(data, analysis["predictions"], figure_path)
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
        description="Run Chapter 4 Simulation 01."
    )
    parser.add_argument("--data-dir", type=Path, default=DEFAULT_DATA_DIR)
    parser.add_argument("--output-dir", type=Path, default=DEFAULT_OUTPUT_DIR)
    args = parser.parse_args()
    results = run_experiment(args.data_dir, args.output_dir)
    print(results["verification"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
