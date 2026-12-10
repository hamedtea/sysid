#!/usr/bin/env python3
"""Illustrate convergence of time averages for a filtered-noise signal."""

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
    / "ergodicity"
)


def load_dataset(data_dir: Path) -> dict[str, np.ndarray]:
    """Load the long realization used for prefix comparisons."""

    data_path = data_dir / "data.npz"
    if not data_path.exists():
        raise FileNotFoundError(
            f"{data_path} does not exist. Generate it first with:\n"
            "python datasets/ch02/synthetic/ergodicity/"
            "generate_data.py"
        )
    with np.load(data_path) as data:
        return {name: data[name] for name in data.files}


def sample_covariance(signal: np.ndarray, max_lag: int) -> np.ndarray:
    """Estimate R(tau) with the finite-record 1/N normalization."""

    n_samples = len(signal)
    values = np.empty(max_lag + 1, dtype=float)
    values[0] = np.sum(signal * signal) / n_samples
    for lag in range(1, max_lag + 1):
        values[lag] = (
            np.sum(signal[lag:] * signal[:-lag]) / n_samples
        )
    return values


def analyze(data: dict[str, np.ndarray]) -> dict[str, object]:
    """Calculate time-average and covariance convergence metrics."""

    signal = np.asarray(data["v"], dtype=float)
    lengths = np.asarray(data["lengths"], dtype=int)
    max_lag = int(np.asarray(data["max_lag"]).item())
    noise_variance = float(np.asarray(data["noise_variance"]).item())
    filter_pole = float(np.asarray(data["filter_pole"]).item())
    theoretical_variance = noise_variance / (1.0 - filter_pole**2)
    lags = np.arange(max_lag + 1)
    theoretical_covariance = theoretical_variance * filter_pole**lags

    means = []
    covariances = []
    covariance_rmse = []
    for length in lengths:
        prefix = signal[:length]
        covariance = sample_covariance(prefix, max_lag)
        means.append(float(np.mean(prefix)))
        covariances.append(covariance)
        covariance_rmse.append(
            float(
                np.sqrt(
                    np.mean((covariance - theoretical_covariance) ** 2)
                )
            )
        )

    final_covariance = covariances[-1]
    return {
        "parameters": {
            "n_samples": len(signal),
            "max_lag": max_lag,
            "filter_pole": filter_pole,
            "noise_variance": noise_variance,
            "theoretical_variance": theoretical_variance,
        },
        "prefixes": {
            "lengths": [int(length) for length in lengths],
            "sample_means": means,
            "absolute_sample_means": [abs(value) for value in means],
            "covariance_rmse": covariance_rmse,
            "final_covariance": final_covariance.tolist(),
            "theoretical_covariance": theoretical_covariance.tolist(),
        },
        "verification": {
            "final_absolute_mean": abs(means[-1]),
            "final_covariance_rmse": covariance_rmse[-1],
        },
    }


def make_figure(
    data: dict[str, np.ndarray],
    results: dict[str, object],
    figure_path: Path,
) -> None:
    """Create the ergodicity convergence figure."""

    signal = np.asarray(data["v"], dtype=float)
    time = np.asarray(data["t"], dtype=float)
    lengths = np.asarray(data["lengths"], dtype=int)
    max_lag = int(np.asarray(data["max_lag"]).item())
    filter_pole = float(np.asarray(data["filter_pole"]).item())
    noise_variance = float(np.asarray(data["noise_variance"]).item())
    theoretical_variance = noise_variance / (1.0 - filter_pole**2)
    lags = np.arange(max_lag + 1)
    theoretical_covariance = theoretical_variance * filter_pole**lags

    prefix_covariances = []
    for length in lengths:
        prefix_covariances.append(
            sample_covariance(signal[:length], max_lag)
        )
    prefix_covariances = np.asarray(prefix_covariances)
    absolute_means = np.asarray(
        results["prefixes"]["absolute_sample_means"]
    )
    covariance_rmse = np.asarray(
        results["prefixes"]["covariance_rmse"]
    )

    figure, axes = plt.subplots(
        2, 2, figsize=(12, 8), constrained_layout=True
    )

    n_plot = min(500, len(signal))
    axes[0, 0].plot(
        time[:n_plot],
        signal[:n_plot],
        color="tab:blue",
    )
    axes[0, 0].set_title("One realization of filtered white noise")
    axes[0, 0].set_xlabel("sample time")
    axes[0, 0].set_ylabel("amplitude")
    axes[0, 0].grid(alpha=0.25)

    axes[0, 1].loglog(
        lengths,
        absolute_means,
        "o-",
        color="tab:orange",
        label=r"$|\bar{s}_N|$",
    )
    axes[0, 1].loglog(
        lengths,
        absolute_means[0] * np.sqrt(lengths[0] / lengths),
        "--",
        color="black",
        label=r"$N^{-1/2}$ reference",
    )
    axes[0, 1].set_title("Convergence of the sample mean")
    axes[0, 1].set_xlabel("record length $N$")
    axes[0, 1].set_ylabel("absolute mean")
    axes[0, 1].legend(fontsize=8)
    axes[0, 1].grid(alpha=0.25, which="both")

    selected_indices = [0, len(lengths) // 2, len(lengths) - 1]
    for index in selected_indices:
        axes[1, 0].plot(
            lags,
            prefix_covariances[index],
            "o-",
            ms=3,
            label=f"N={lengths[index]}",
        )
    axes[1, 0].plot(
        lags,
        theoretical_covariance,
        "k--",
        label="theoretical covariance",
    )
    axes[1, 0].set_title("Sample covariance convergence")
    axes[1, 0].set_xlabel(r"lag $\tau$")
    axes[1, 0].set_ylabel(r"$\widehat{R}_N(\tau)$")
    axes[1, 0].legend(fontsize=8)
    axes[1, 0].grid(alpha=0.25)

    axes[1, 1].loglog(
        lengths,
        covariance_rmse,
        "o-",
        color="tab:purple",
    )
    axes[1, 1].set_title("Covariance RMSE versus record length")
    axes[1, 1].set_xlabel("record length $N$")
    axes[1, 1].set_ylabel("RMSE")
    axes[1, 1].grid(alpha=0.25, which="both")

    figure.suptitle("Chapter 2 — Single-realization ergodicity")
    figure_path.parent.mkdir(parents=True, exist_ok=True)
    figure.savefig(figure_path, dpi=160)
    plt.close(figure)


def run_experiment(data_dir: Path, output_dir: Path) -> dict[str, object]:
    """Load, analyze, plot, and save ergodicity results."""

    data = load_dataset(data_dir)
    results = analyze(data)
    figure_path = output_dir / "figures" / "ergodicity.png"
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
        description="Run Chapter 2 Simulation 07."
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
