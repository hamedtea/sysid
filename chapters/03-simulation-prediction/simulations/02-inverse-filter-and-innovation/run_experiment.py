#!/usr/bin/env python3
"""Simulation 02: inverse filtering and innovation recovery."""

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
    inverse_filter_noise_ar1,
    load_npz,
    repository_reference,
    save_json,
)


DEFAULT_DATA_DIR = (
    REPOSITORY_ROOT
    / "datasets"
    / "ch03"
    / "synthetic"
    / "inverse-filter-and-innovation"
)
DEFAULT_OUTPUT_DIR = Path(__file__).resolve().parent


def analyze(data: dict[str, np.ndarray]) -> dict[str, object]:
    """Compare stable and unstable causal inverse filtering."""

    innovation = np.asarray(data["e"], dtype=float)
    v_min = np.asarray(data["v_minimum_phase"], dtype=float)
    recovered_min = inverse_filter_noise_ar1(
        v_min,
        float(np.asarray(data["h_pole"]).item()),
        zero=0.0,
    )
    stored_recovered_min = np.asarray(
        data["e_recovered_minimum_phase"], dtype=float
    )
    v_nonmin = np.asarray(data["v_nonminimum_phase"], dtype=float)
    recovered_nonmin = inverse_filter_noise_ar1(
        v_nonmin,
        float(np.asarray(data["h_pole"]).item()),
        zero=float(np.asarray(data["zero_nonminimum"]).item()),
    )
    stored_recovered_nonmin = np.asarray(
        data["e_recovered_nonminimum_phase"], dtype=float
    )
    # The retained archive starts after burn-in, so the first retained sample
    # lacks one pre-record value needed by a causal inverse initialized from
    # zero.  Evaluate the stable inverse after that finite-record transient.
    min_error = recovered_min[1:] - innovation[1:]
    stored_min_error = stored_recovered_min - innovation
    nonmin_magnitude = np.abs(stored_recovered_nonmin)
    h_pole = float(np.asarray(data["h_pole"]).item())
    zero_nonminimum = float(np.asarray(data["zero_nonminimum"]).item())
    minimum_filter_residual = v_min[1:] - (
        h_pole * v_min[:-1] + innovation[1:]
    )
    nonminimum_filter_residual = v_nonmin[1:] - (
        h_pole * v_nonmin[:-1]
        + innovation[1:]
        - zero_nonminimum * innovation[:-1]
    )
    return {
        "parameters": {
            "n_samples": int(len(innovation)),
            "h_pole": h_pole,
            "zero_nonminimum": zero_nonminimum,
            "finite_record_inverse_evaluation_starts_at": 1,
        },
        "verification": {
            "minimum_phase_filter_equation_max_abs_error": float(
                np.max(np.abs(minimum_filter_residual))
            ),
            "nonminimum_phase_filter_equation_max_abs_error": float(
                np.max(np.abs(nonminimum_filter_residual))
            ),
            "minimum_phase_recovery_max_abs_error": float(
                np.max(np.abs(min_error))
            ),
            "minimum_phase_recovery_rmse": float(
                np.sqrt(np.mean(min_error**2))
            ),
            "stored_full_record_recovery_max_abs_error": float(
                np.max(np.abs(stored_min_error))
            ),
            "nonminimum_phase_recovered_final_abs": float(
                nonmin_magnitude[-1]
            ),
            "nonminimum_phase_growth_factor": float(
                nonmin_magnitude[-1]
                / max(float(np.median(nonmin_magnitude[:20])), 1e-12)
            ),
        },
    }


def make_figure(
    data: dict[str, np.ndarray],
    figure_path: Path,
) -> None:
    """Create the inverse-filter comparison figure."""

    time = np.asarray(data["t"], dtype=float)
    innovation = np.asarray(data["e"], dtype=float)
    v_min = np.asarray(data["v_minimum_phase"], dtype=float)
    recovered_min = np.asarray(
        data["e_recovered_minimum_phase"], dtype=float
    )
    v_nonmin = np.asarray(data["v_nonminimum_phase"], dtype=float)
    recovered_nonmin = np.asarray(
        data["e_recovered_nonminimum_phase"], dtype=float
    )
    n_plot = min(220, len(time))

    figure, axes = plt.subplots(2, 2, figsize=(12, 8), constrained_layout=True)
    axes[0, 0].plot(time[:n_plot], innovation[:n_plot], label=r"true $e(t)$")
    axes[0, 0].plot(
        time[:n_plot], v_min[:n_plot], label=r"$v(t)=H(q)e(t)$", alpha=0.8
    )
    axes[0, 0].set_title("Minimum-phase noise model")
    axes[0, 0].set_xlabel("sample time")
    axes[0, 0].set_ylabel("amplitude")
    axes[0, 0].legend(fontsize=8)
    axes[0, 0].grid(alpha=0.25)

    axes[0, 1].plot(
        time[:n_plot], innovation[:n_plot], label=r"true $e(t)$", color="black"
    )
    axes[0, 1].plot(
        time[:n_plot], recovered_min[:n_plot], "--", label=r"$H^{-1}(q)v(t)$"
    )
    axes[0, 1].set_title("Stable causal inverse recovery")
    axes[0, 1].set_xlabel("sample time")
    axes[0, 1].set_ylabel("amplitude")
    axes[0, 1].legend(fontsize=8)
    axes[0, 1].grid(alpha=0.25)

    axes[1, 0].plot(time[:n_plot], v_nonmin[:n_plot], label=r"$v(t)$")
    axes[1, 0].plot(
        time[:n_plot], recovered_nonmin[:n_plot], label=r"unstable $H^{-1}(q)v(t)$"
    )
    axes[1, 0].set_title("Stable filter with non-minimum-phase zero")
    axes[1, 0].set_xlabel("sample time")
    axes[1, 0].set_ylabel("amplitude")
    axes[1, 0].legend(fontsize=8)
    axes[1, 0].grid(alpha=0.25)

    axes[1, 1].semilogy(
        time,
        np.maximum(np.abs(recovered_nonmin), 1e-16),
        color="tab:red",
        label=r"$|e_{\mathrm{recovered}}(t)|$",
    )
    axes[1, 1].axhline(
        np.sqrt(np.asarray(data["noise_variance"]).item()),
        color="black",
        linestyle="--",
        label="innovation scale",
    )
    axes[1, 1].set_title("Unstable inverse growth")
    axes[1, 1].set_xlabel("sample time")
    axes[1, 1].set_ylabel("absolute value, log scale")
    axes[1, 1].legend(fontsize=8)
    axes[1, 1].grid(alpha=0.25, which="both")

    figure.suptitle("Chapter 3 — Inverse filter and innovation recovery")
    figure_path.parent.mkdir(parents=True, exist_ok=True)
    figure.savefig(figure_path, dpi=160)
    plt.close(figure)


def run_experiment(
    data_dir: Path = DEFAULT_DATA_DIR,
    output_dir: Path = DEFAULT_OUTPUT_DIR,
) -> dict[str, object]:
    """Load data, analyze inverse filtering, plot, and save results."""

    data = load_npz(data_dir)
    results = analyze(data)
    figure_path = output_dir / "figures" / "inverse-filter-and-innovation.png"
    make_figure(data, figure_path)
    results["files"] = {
        "figure": repository_reference(figure_path),
        "dataset": repository_reference(data_dir),
    }
    save_json(output_dir / "results.json", results)
    return results


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Run Chapter 3 Simulation 02."
    )
    parser.add_argument("--data-dir", type=Path, default=DEFAULT_DATA_DIR)
    parser.add_argument("--output-dir", type=Path, default=DEFAULT_OUTPUT_DIR)
    args = parser.parse_args()
    results = run_experiment(args.data_dir, args.output_dir)
    print(results["verification"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
