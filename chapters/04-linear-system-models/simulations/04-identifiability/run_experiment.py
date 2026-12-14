#!/usr/bin/env python3
"""Simulation 04: predictor-gradient identifiability test."""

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
    REPOSITORY_ROOT
    / "datasets"
    / "ch04"
    / "synthetic"
    / "identifiability"
)
DEFAULT_OUTPUT_DIR = Path(__file__).resolve().parent
FINITE_DIFFERENCE_STEP = 1e-6


def oe_response(theta: np.ndarray, omega: np.ndarray) -> np.ndarray:
    """Evaluate an OE transfer function on the unit circle."""

    theta = np.asarray(theta, dtype=float)
    delay = np.exp(-1j * omega)
    if len(theta) == 3:
        numerator = theta[0] * delay + theta[1] * delay**2
        denominator = 1.0 + theta[2] * delay
    elif len(theta) == 4:
        numerator = theta[0] * delay + theta[1] * delay**2
        denominator = 1.0 + theta[2] * delay + theta[3] * delay**2
    else:
        raise ValueError("OE parameter vector must have length 3 or 4")
    return numerator / denominator


def predictor_gradient(
    theta: np.ndarray,
    omega: np.ndarray,
    step: float = FINITE_DIFFERENCE_STEP,
) -> np.ndarray:
    """Return Psi with shape frequency x parameter x predictor-channel."""

    theta = np.asarray(theta, dtype=float)
    gradient = np.zeros((len(omega), len(theta), 2), dtype=complex)
    for parameter_index in range(len(theta)):
        perturbation = np.zeros_like(theta)
        perturbation[parameter_index] = step
        plus = oe_response(theta + perturbation, omega)
        minus = oe_response(theta - perturbation, omega)
        gradient[:, parameter_index, 0] = (plus - minus) / (2.0 * step)
        gradient[:, parameter_index, 1] = 0.0
    return gradient


def gram_matrix(gradient: np.ndarray) -> np.ndarray:
    """Approximate (2 pi)^(-1) integral Psi Psi* by frequency averaging."""

    matrix = np.einsum("fdi,fei->de", gradient, gradient.conj())
    return np.real_if_close(matrix / gradient.shape[0]).real


def analyze(data: dict[str, np.ndarray]) -> dict[str, object]:
    """Compare identifiable and common-factor parameterizations."""

    omega = np.asarray(data["omega"], dtype=float)
    theta_identifiable = np.asarray(data["theta_identifiable"], dtype=float)
    theta_common = np.asarray(data["theta_common"], dtype=float)
    theta_base = np.asarray(data["theta_base"], dtype=float)
    gradient_identifiable = predictor_gradient(theta_identifiable, omega)
    gradient_common = predictor_gradient(theta_common, omega)
    gamma_identifiable = gram_matrix(gradient_identifiable)
    gamma_common = gram_matrix(gradient_common)
    eigen_identifiable = np.linalg.eigvalsh(gamma_identifiable)
    eigen_common = np.linalg.eigvalsh(gamma_common)
    response_base = oe_response(theta_base, omega)
    response_common = oe_response(theta_common, omega)
    common_eigenvalues, common_eigenvectors = np.linalg.eigh(gamma_common)
    null_direction = common_eigenvectors[:, 0]
    directional_gradient = np.einsum(
        "d,fdi->fi", null_direction, gradient_common
    )
    sensitivity = np.linalg.norm(directional_gradient, axis=1)
    max_identifiable = max(float(eigen_identifiable[-1]), 1e-30)
    max_common = max(float(eigen_common[-1]), 1e-30)
    rank_identifiable = int(
        np.sum(eigen_identifiable > max_identifiable * 1e-8)
    )
    rank_common = int(np.sum(eigen_common > max_common * 1e-8))
    return {
        "parameters": {
            "n_frequency_points": int(len(omega)),
            "finite_difference_step": FINITE_DIFFERENCE_STEP,
        },
        "verification": {
            "identifiable_gram_eigenvalues": eigen_identifiable.tolist(),
            "common_factor_gram_eigenvalues": eigen_common.tolist(),
            "identifiable_condition_number": float(
                eigen_identifiable[-1] / eigen_identifiable[0]
            ),
            "common_factor_condition_number": float(
                eigen_common[-1]
                / max(eigen_common[0], np.finfo(float).tiny)
            ),
            "identifiable_numerical_rank": rank_identifiable,
            "common_factor_numerical_rank": rank_common,
            "common_factor_response_max_abs_difference": float(
                np.max(np.abs(response_base - response_common))
            ),
            "common_factor_directional_gradient_max_abs": float(
                np.max(sensitivity)
            ),
        },
        "arrays": {
            "response_base": response_base,
            "response_common": response_common,
            "gradient_identifiable": gradient_identifiable,
            "gradient_common": gradient_common,
            "gamma_identifiable": gamma_identifiable,
            "gamma_common": gamma_common,
            "eigen_identifiable": eigen_identifiable,
            "eigen_common": eigen_common,
            "null_direction": null_direction,
            "directional_sensitivity": sensitivity,
        },
    }


def make_figure(
    data: dict[str, np.ndarray],
    analysis: dict[str, object],
    figure_path: Path,
) -> None:
    """Create the local-identifiability figure."""

    omega = np.asarray(data["omega"])
    arrays = analysis["arrays"]
    figure, axes = plt.subplots(2, 2, figsize=(12, 8), constrained_layout=True)
    axes[0, 0].plot(
        omega,
        np.abs(arrays["response_base"]),
        label="base OE",
        color="black",
    )
    axes[0, 0].plot(
        omega,
        np.abs(arrays["response_common"]),
        "--",
        label="common-factor OE",
        color="tab:red",
    )
    axes[0, 0].set_title("Equal transfer functions after cancellation")
    axes[0, 0].set_xlabel(r"$\omega$")
    axes[0, 0].set_ylabel(r"$|G(e^{\mathrm{i}\omega})|$")
    axes[0, 0].legend(fontsize=8)
    axes[0, 0].grid(alpha=0.25)

    eigen_identifiable = np.asarray(arrays["eigen_identifiable"])
    eigen_common = np.asarray(arrays["eigen_common"])
    positions_identifiable = np.arange(len(eigen_identifiable))
    positions_common = np.arange(len(eigen_common)) + len(eigen_identifiable) + 1
    axes[0, 1].semilogy(
        positions_identifiable,
        eigen_identifiable,
        "o",
        label="no common factor",
    )
    axes[0, 1].semilogy(
        positions_common,
        np.maximum(eigen_common, np.finfo(float).tiny),
        "s",
        label="common factor",
    )
    axes[0, 1].set_xticks(
        [positions_identifiable[-1], positions_common[-1]],
        ["identifiable", "common factor"],
    )
    axes[0, 1].set_title(r"Eigenvalues of $\Gamma_1$")
    axes[0, 1].set_ylabel("eigenvalue, log scale")
    axes[0, 1].legend(fontsize=8)
    axes[0, 1].grid(alpha=0.25, which="both")

    sensitivity = np.asarray(arrays["directional_sensitivity"])
    axes[1, 0].semilogy(
        omega,
        np.maximum(sensitivity, np.finfo(float).tiny),
        color="tab:purple",
    )
    axes[1, 0].set_title("Nearly-null common-factor direction")
    axes[1, 0].set_xlabel(r"$\omega$")
    axes[1, 0].set_ylabel("directional sensitivity, log scale")
    axes[1, 0].grid(alpha=0.25, which="both")

    gamma_common = np.asarray(arrays["gamma_common"])
    image = axes[1, 1].imshow(
        np.abs(gamma_common),
        cmap="viridis",
        interpolation="nearest",
    )
    axes[1, 1].set_title(r"Common-factor $\Gamma_1$ magnitude")
    axes[1, 1].set_xlabel("parameter index")
    axes[1, 1].set_ylabel("parameter index")
    figure.colorbar(image, ax=axes[1, 1], fraction=0.046, pad=0.04)

    figure.suptitle("Chapter 4 — Local identifiability")
    figure_path.parent.mkdir(parents=True, exist_ok=True)
    figure.savefig(figure_path, dpi=160)
    plt.close(figure)


def run_experiment(
    data_dir: Path = DEFAULT_DATA_DIR,
    output_dir: Path = DEFAULT_OUTPUT_DIR,
) -> dict[str, object]:
    """Load data, calculate Gram matrices, plot, and save results."""

    data = load_npz(data_dir)
    analysis = analyze(data)
    figure_path = output_dir / "figures" / "identifiability.png"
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
        description="Run Chapter 4 Simulation 04."
    )
    parser.add_argument("--data-dir", type=Path, default=DEFAULT_DATA_DIR)
    parser.add_argument("--output-dir", type=Path, default=DEFAULT_OUTPUT_DIR)
    args = parser.parse_args()
    results = run_experiment(args.data_dir, args.output_dir)
    print(results["verification"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
