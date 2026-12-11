#!/usr/bin/env python3
"""Simulation 01: model simulation, equations (3.1)--(3.3)."""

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

from common import load_npz, repository_reference, save_json  # noqa: E402


DEFAULT_DATA_DIR = (
    REPOSITORY_ROOT / "datasets" / "ch03" / "synthetic" / "model-simulation"
)
DEFAULT_OUTPUT_DIR = Path(__file__).resolve().parent


def analyze(data: dict[str, np.ndarray]) -> dict[str, object]:
    """Verify the model decomposition and basic stochastic properties."""

    input_signal = np.asarray(data["u"], dtype=float)
    innovation = np.asarray(data["e"], dtype=float)
    clean = np.asarray(data["y_clean"], dtype=float)
    disturbance = np.asarray(data["v"], dtype=float)
    measured = np.asarray(data["y"], dtype=float)
    decomposition_error = measured - clean - disturbance
    noise_variance = float(np.asarray(data["noise_variance"]).item())
    return {
        "parameters": {
            "n_samples": int(len(input_signal)),
            "sample_period": float(np.asarray(data["sample_period"]).item()),
            "burn_in": int(np.asarray(data["burn_in"]).item()),
            "seed": int(np.asarray(data["seed"]).item()),
        },
        "sample_statistics": {
            "input_rms": float(np.sqrt(np.mean(input_signal**2))),
            "innovation_variance": float(np.var(innovation)),
            "disturbance_variance": float(np.var(disturbance)),
            "clean_output_variance": float(np.var(clean)),
            "measured_output_variance": float(np.var(measured)),
        },
        "theoretical": {"innovation_variance": noise_variance},
        "verification": {
            "max_output_decomposition_error": float(
                np.max(np.abs(decomposition_error))
            ),
            "innovation_variance_relative_error": float(
                abs(np.var(innovation) - noise_variance) / noise_variance
            ),
        },
    }


def make_figure(
    data: dict[str, np.ndarray],
    results: dict[str, object],
    figure_path: Path,
) -> None:
    """Create the model-simulation verification figure."""

    time = np.asarray(data["t"], dtype=float)
    input_signal = np.asarray(data["u"], dtype=float)
    innovation = np.asarray(data["e"], dtype=float)
    clean = np.asarray(data["y_clean"], dtype=float)
    disturbance = np.asarray(data["v"], dtype=float)
    measured = np.asarray(data["y"], dtype=float)
    n_plot = min(500, len(time))
    residual = measured - clean - disturbance

    figure, axes = plt.subplots(2, 2, figsize=(12, 8), constrained_layout=True)
    axes[0, 0].plot(time[:n_plot], input_signal[:n_plot], color="tab:orange")
    axes[0, 0].set_title("Known input $u(t)$")
    axes[0, 0].set_xlabel("sample time")
    axes[0, 0].set_ylabel("amplitude")
    axes[0, 0].grid(alpha=0.25)

    axes[0, 1].plot(
        time[:n_plot], clean[:n_plot], label=r"clean $y^*(t)$", color="tab:blue"
    )
    axes[0, 1].plot(
        time[:n_plot], disturbance[:n_plot], label=r"disturbance $v^*(t)$", color="tab:red"
    )
    axes[0, 1].set_title("Equation (3.2) and (3.3) components")
    axes[0, 1].set_xlabel("sample time")
    axes[0, 1].set_ylabel("amplitude")
    axes[0, 1].legend(fontsize=8)
    axes[0, 1].grid(alpha=0.25)

    axes[1, 0].plot(
        time[:n_plot], measured[:n_plot], label=r"measured $y(t)$", color="black"
    )
    axes[1, 0].plot(
        time[:n_plot], clean[:n_plot], "--", label=r"$y^*(t)$", color="tab:blue"
    )
    axes[1, 0].plot(
        time[:n_plot], disturbance[:n_plot], ":", label=r"$v^*(t)$", color="tab:red"
    )
    axes[1, 0].set_title(r"Equation (3.3): $y(t)=y^*(t)+v^*(t)$")
    axes[1, 0].set_xlabel("sample time")
    axes[1, 0].set_ylabel("amplitude")
    axes[1, 0].legend(fontsize=8)
    axes[1, 0].grid(alpha=0.25)

    axes[1, 1].plot(time[:n_plot], residual[:n_plot], color="tab:purple")
    axes[1, 1].set_title("Output decomposition residual")
    axes[1, 1].set_xlabel("sample time")
    axes[1, 1].set_ylabel("$y-y^*-v^*$")
    axes[1, 1].ticklabel_format(axis="y", style="sci", scilimits=(-3, 3))
    axes[1, 1].grid(alpha=0.25)

    figure.suptitle("Chapter 3 — Model simulation")
    figure_path.parent.mkdir(parents=True, exist_ok=True)
    figure.savefig(figure_path, dpi=160)
    plt.close(figure)


def run_experiment(
    data_dir: Path = DEFAULT_DATA_DIR,
    output_dir: Path = DEFAULT_OUTPUT_DIR,
) -> dict[str, object]:
    """Load data, analyze it, create the figure, and save results."""

    data = load_npz(data_dir)
    results = analyze(data)
    figure_path = output_dir / "figures" / "model-simulation.png"
    make_figure(data, results, figure_path)
    results["files"] = {
        "figure": repository_reference(figure_path),
        "dataset": repository_reference(data_dir),
    }
    save_json(output_dir / "results.json", results)
    return results


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Run Chapter 3 Simulation 01."
    )
    parser.add_argument("--data-dir", type=Path, default=DEFAULT_DATA_DIR)
    parser.add_argument("--output-dir", type=Path, default=DEFAULT_OUTPUT_DIR)
    parser.add_argument("--show", action="store_true", help="reserved for compatibility")
    args = parser.parse_args()
    results = run_experiment(args.data_dir, args.output_dir)
    print(results["verification"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
