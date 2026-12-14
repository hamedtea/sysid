#!/usr/bin/env python3
"""Simulation 02: exact and Euler state-space sampling."""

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
    repository_reference,
    save_json,
)


DEFAULT_DATA_DIR = (
    REPOSITORY_ROOT
    / "datasets"
    / "ch04"
    / "synthetic"
    / "physical-state-space-sampling"
)
DEFAULT_OUTPUT_DIR = Path(__file__).resolve().parent
PERIOD_TAGS = {"0.1": "0p1", "0.5": "0p5"}


def analyze(data: dict[str, np.ndarray]) -> dict[str, object]:
    """Calculate exact-versus-Euler discretization errors."""

    comparisons: dict[str, dict[str, float]] = {}
    eigenvalues: dict[str, dict[str, list[float]]] = {}
    for period, tag in PERIOD_TAGS.items():
        exact = np.asarray(data[f"y_exact_{tag}"], dtype=float)
        euler = np.asarray(data[f"y_euler_{tag}"], dtype=float)
        difference = exact - euler
        comparisons[period] = {
            "rmse": float(np.sqrt(np.mean(difference**2))),
            "max_abs_error": float(np.max(np.abs(difference))),
            "relative_rmse": float(
                np.sqrt(np.mean(difference**2))
                / max(np.sqrt(np.mean(exact**2)), 1e-12)
            ),
        }
        eigenvalues[period] = {
            "exact": np.linalg.eigvals(data[f"A_exact_{tag}"]).real.tolist(),
            "Euler": np.linalg.eigvals(data[f"A_euler_{tag}"]).real.tolist(),
        }
    return {
        "parameters": {
            "n_samples": int(np.asarray(data["n_samples"]).item()),
            "sample_periods": list(PERIOD_TAGS),
        },
        "verification": {
            "comparison": comparisons,
            "discrete_eigenvalues": eigenvalues,
        },
    }


def make_figure(data: dict[str, np.ndarray], figure_path: Path) -> None:
    """Create the exact-versus-Euler comparison figure."""

    figure, axes = plt.subplots(2, 2, figsize=(12, 8), constrained_layout=True)
    for axis, (period, tag) in zip(axes.flat[:2], PERIOD_TAGS.items()):
        time = np.asarray(data[f"t_{tag}"])
        exact = np.asarray(data[f"y_exact_{tag}"])
        euler = np.asarray(data[f"y_euler_{tag}"])
        axis.plot(time, exact, color="black", label="exact ZOH")
        axis.plot(time, euler, "--", color="tab:orange", label="Euler")
        axis.set_title(f"State-space sampling, T={period}")
        axis.set_xlabel("time")
        axis.set_ylabel("output")
        axis.legend(fontsize=8)
        axis.grid(alpha=0.25)

    for period, tag in PERIOD_TAGS.items():
        time = np.asarray(data[f"t_{tag}"])
        difference = np.abs(
            np.asarray(data[f"y_exact_{tag}"])
            - np.asarray(data[f"y_euler_{tag}"])
        )
        axes[1, 0].plot(time, difference, label=f"T={period}")
    axes[1, 0].set_title("Absolute discretization error")
    axes[1, 0].set_xlabel("time")
    axes[1, 0].set_ylabel(r"$|y_{\mathrm{exact}}-y_{\mathrm{Euler}}|$")
    axes[1, 0].legend(fontsize=8)
    axes[1, 0].grid(alpha=0.25)

    labels = list(PERIOD_TAGS)
    rmses = [
        float(
            np.sqrt(
                np.mean(
                    (
                        data[f"y_exact_{tag}"]
                        - data[f"y_euler_{tag}"]
                    )
                    ** 2
                )
            )
        )
        for tag in PERIOD_TAGS.values()
    ]
    axes[1, 1].bar(labels, rmses, color=["tab:blue", "tab:red"])
    axes[1, 1].set_title("RMSE grows with sampling period")
    axes[1, 1].set_xlabel("sampling period T")
    axes[1, 1].set_ylabel("RMSE")
    axes[1, 1].grid(alpha=0.25, axis="y")

    figure.suptitle("Chapter 4 — Physical state-space sampling")
    figure_path.parent.mkdir(parents=True, exist_ok=True)
    figure.savefig(figure_path, dpi=160)
    plt.close(figure)


def run_experiment(
    data_dir: Path = DEFAULT_DATA_DIR,
    output_dir: Path = DEFAULT_OUTPUT_DIR,
) -> dict[str, object]:
    """Load data, compare discretizations, plot, and save results."""

    data = load_npz(data_dir)
    analysis = analyze(data)
    figure_path = output_dir / "figures" / "physical-state-space-sampling.png"
    make_figure(data, figure_path)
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
        description="Run Chapter 4 Simulation 02."
    )
    parser.add_argument("--data-dir", type=Path, default=DEFAULT_DATA_DIR)
    parser.add_argument("--output-dir", type=Path, default=DEFAULT_OUTPUT_DIR)
    args = parser.parse_args()
    results = run_experiment(args.data_dir, args.output_dir)
    print(results["verification"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
