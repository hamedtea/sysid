#!/usr/bin/env python3
"""Verify the matrix spectrum relation for a two-by-two system."""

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
    / "mimo-spectra"
)


def load_dataset(data_dir: Path) -> dict[str, np.ndarray]:
    """Load the MIMO source data."""

    data_path = data_dir / "data.npz"
    if not data_path.exists():
        raise FileNotFoundError(
            f"{data_path} does not exist. Generate it first with:\n"
            "python datasets/ch02/synthetic/mimo-spectra/"
            "generate_data.py"
        )
    with np.load(data_path) as data:
        return {name: data[name] for name in data.files}


def scalar_filter(
    omega: np.ndarray,
    pole: float,
    delayed_gain: float,
    direct_gain: float = 0.0,
) -> np.ndarray:
    """Evaluate direct_gain + delayed_gain q^-1/(1-pole q^-1)."""

    return direct_gain + (
        delayed_gain * np.exp(-1j * omega)
        / (1.0 - pole * np.exp(-1j * omega))
    )


def transfer_matrices(
    omega: np.ndarray | float,
) -> tuple[np.ndarray, np.ndarray]:
    """Return G(exp(i omega)) and H(exp(i omega))."""

    scalar_input = np.ndim(omega) == 0
    omega_array = np.atleast_1d(np.asarray(omega, dtype=float))
    n_frequencies = len(omega_array)
    g = np.zeros((n_frequencies, 2, 2), dtype=complex)
    h = np.zeros((n_frequencies, 2, 2), dtype=complex)

    g[:, 0, 0] = scalar_filter(omega_array, 0.5, 0.7)
    g[:, 0, 1] = scalar_filter(omega_array, 0.4, 0.2)
    g[:, 1, 0] = scalar_filter(omega_array, 0.3, -0.1)
    g[:, 1, 1] = scalar_filter(omega_array, 0.6, 0.6)

    h[:, 0, 0] = scalar_filter(omega_array, 0.4, 0.0, 1.0)
    h[:, 0, 1] = scalar_filter(omega_array, 0.3, 0.15)
    h[:, 1, 0] = scalar_filter(omega_array, 0.2, 0.1)
    h[:, 1, 1] = scalar_filter(omega_array, 0.5, 0.0, 1.0)

    if scalar_input:
        return g[0], h[0]
    return g, h


def theoretical_output_spectrum(
    omega: np.ndarray,
    lambda_u: np.ndarray,
    lambda_e: np.ndarray,
) -> np.ndarray:
    """Evaluate Phi_y = G Lambda_u G^H + H Lambda_e H^H."""

    g, h = transfer_matrices(omega)
    g_conjugate_transpose = np.swapaxes(g.conj(), -1, -2)
    h_conjugate_transpose = np.swapaxes(h.conj(), -1, -2)
    return (
        g @ lambda_u @ g_conjugate_transpose
        + h @ lambda_e @ h_conjugate_transpose
    )


def averaged_cross_spectrum(
    signal: np.ndarray,
    n_segments: int,
    sample_period: float,
) -> tuple[np.ndarray, np.ndarray]:
    """Average matrix periodograms from vector-valued segments."""

    segment_length = len(signal) // n_segments
    trimmed = signal[: n_segments * segment_length]
    segments = trimmed.reshape(n_segments, segment_length, 2)
    coefficients = np.fft.fft(segments, axis=1) / np.sqrt(
        segment_length
    )
    spectrum = np.einsum(
        "mfi,mfj->fij",
        coefficients,
        coefficients.conj(),
    ) / n_segments
    omega = 2.0 * np.pi * np.fft.fftfreq(
        segment_length, d=sample_period
    )
    return omega, spectrum


def analyze(data: dict[str, np.ndarray]) -> dict[str, object]:
    """Compare empirical and theoretical output spectral matrices."""

    output = np.asarray(data["y"], dtype=float)
    n_samples = len(output)
    sample_period = float(np.asarray(data["sample_period"]).item())
    lambda_u = np.asarray(data["lambda_u"], dtype=float)
    lambda_e = np.asarray(data["lambda_e"], dtype=float)
    n_segments = 16

    omega, empirical = averaged_cross_spectrum(
        output, n_segments, sample_period
    )
    positive = np.arange(len(omega) // 2)
    positive_omega = omega[positive]
    empirical_positive = empirical[positive]
    theoretical_positive = theoretical_output_spectrum(
        positive_omega, lambda_u, lambda_e
    )

    empirical_diagonal = np.real(
        np.stack(
            [
                empirical_positive[:, 0, 0],
                empirical_positive[:, 1, 1],
            ],
            axis=1,
        )
    )
    theoretical_diagonal = np.real(
        np.stack(
            [
                theoretical_positive[:, 0, 0],
                theoretical_positive[:, 1, 1],
            ],
            axis=1,
        )
    )
    diagonal_relative_rmse = float(
        np.sqrt(
            np.mean(
                ((empirical_diagonal - theoretical_diagonal)
                 / theoretical_diagonal)
                ** 2
            )
        )
    )
    cross_difference = (
        empirical_positive[:, 0, 1]
        - theoretical_positive[:, 0, 1]
    )
    cross_relative_rmse = float(
        np.sqrt(np.mean(np.abs(cross_difference) ** 2))
        / np.mean(np.abs(theoretical_positive[:, 0, 1]))
    )
    selected_index = min(8, len(positive_omega) - 1)

    return {
        "parameters": {
            "n_samples": n_samples,
            "sample_period": sample_period,
            "n_averaged_segments": n_segments,
            "segment_length": n_samples // n_segments,
        },
        "verification": {
            "diagonal_relative_rmse": diagonal_relative_rmse,
            "cross_spectrum_relative_rmse": cross_relative_rmse,
        },
        "selected_frequency": {
            "omega_rad_per_sample": float(positive_omega[selected_index]),
            "theoretical_real_matrix": np.real(
                theoretical_positive[selected_index]
            ).tolist(),
            "estimated_real_matrix": np.real(
                empirical_positive[selected_index]
            ).tolist(),
        },
    }


def make_figure(
    data: dict[str, np.ndarray],
    results: dict[str, object],
    figure_path: Path,
) -> None:
    """Create the MIMO spectrum figure."""

    output = np.asarray(data["y"], dtype=float)
    n_samples = len(output)
    sample_period = float(np.asarray(data["sample_period"]).item())
    lambda_u = np.asarray(data["lambda_u"], dtype=float)
    lambda_e = np.asarray(data["lambda_e"], dtype=float)
    omega, empirical = averaged_cross_spectrum(
        output, 16, sample_period
    )
    positive = np.arange(len(omega) // 2)
    positive_omega = omega[positive]
    empirical = empirical[positive]
    theoretical = theoretical_output_spectrum(
        positive_omega, lambda_u, lambda_e
    )
    time = np.asarray(data["t"], dtype=float)

    figure, axes = plt.subplots(
        2, 2, figsize=(12, 8), constrained_layout=True
    )

    n_plot = min(500, n_samples)
    axes[0, 0].plot(
        time[:n_plot],
        output[:n_plot, 0],
        label=r"$y_1(k)$",
        color="tab:blue",
    )
    axes[0, 0].plot(
        time[:n_plot],
        output[:n_plot, 1],
        label=r"$y_2(k)$",
        color="tab:orange",
    )
    axes[0, 0].set_title("Two output channels")
    axes[0, 0].set_xlabel("sample time")
    axes[0, 0].set_ylabel("amplitude")
    axes[0, 0].legend(fontsize=8)
    axes[0, 0].grid(alpha=0.25)

    axes[0, 1].semilogy(
        positive_omega,
        np.real(theoretical[:, 0, 0]),
        color="tab:blue",
        linewidth=2.0,
        label=r"theory $\Phi_{y,11}$",
    )
    axes[0, 1].semilogy(
        positive_omega,
        np.real(empirical[:, 0, 0]),
        "--",
        color="tab:blue",
        alpha=0.7,
        label=r"estimate $\Phi_{y,11}$",
    )
    axes[0, 1].semilogy(
        positive_omega,
        np.real(theoretical[:, 1, 1]),
        color="tab:orange",
        linewidth=2.0,
        label=r"theory $\Phi_{y,22}$",
    )
    axes[0, 1].semilogy(
        positive_omega,
        np.real(empirical[:, 1, 1]),
        "--",
        color="tab:orange",
        alpha=0.7,
        label=r"estimate $\Phi_{y,22}$",
    )
    axes[0, 1].set_title("Diagonal output spectra")
    axes[0, 1].set_xlabel(r"frequency $\omega$ [rad/sample]")
    axes[0, 1].set_ylabel("spectral magnitude")
    axes[0, 1].legend(fontsize=7)
    axes[0, 1].grid(alpha=0.25, which="both")

    axes[1, 0].plot(
        positive_omega,
        np.real(theoretical[:, 0, 1]),
        color="tab:green",
        linewidth=2.0,
        label="theoretical real cross-spectrum",
    )
    axes[1, 0].plot(
        positive_omega,
        np.real(empirical[:, 0, 1]),
        "--",
        color="tab:red",
        alpha=0.7,
        label="estimated real cross-spectrum",
    )
    axes[1, 0].set_title(r"Cross-spectrum $\Phi_{y,12}(\omega)$")
    axes[1, 0].set_xlabel(r"frequency $\omega$ [rad/sample]")
    axes[1, 0].set_ylabel("real part")
    axes[1, 0].legend(fontsize=7)
    axes[1, 0].grid(alpha=0.25)

    selected = 8
    matrix_image = axes[1, 1].imshow(
        np.real(theoretical[selected]),
        cmap="viridis",
        vmin=0.0,
    )
    axes[1, 1].set_title(
        "Theoretical spectral matrix "
        f"at $\\omega={positive_omega[selected]:.3f}$"
    )
    axes[1, 1].set_xlabel("output index")
    axes[1, 1].set_ylabel("output index")
    axes[1, 1].set_xticks([0, 1], labels=["1", "2"])
    axes[1, 1].set_yticks([0, 1], labels=["1", "2"])
    for row in range(2):
        for column in range(2):
            axes[1, 1].text(
                column,
                row,
                f"{np.real(theoretical[selected, row, column]):.3f}",
                ha="center",
                va="center",
                color="white",
            )
    figure.colorbar(matrix_image, ax=axes[1, 1], fraction=0.046)

    figure.suptitle("Chapter 2 — Multivariable output spectra")
    figure_path.parent.mkdir(parents=True, exist_ok=True)
    figure.savefig(figure_path, dpi=160)
    plt.close(figure)


def run_experiment(data_dir: Path, output_dir: Path) -> dict[str, object]:
    """Load, analyze, plot, and save MIMO results."""

    data = load_dataset(data_dir)
    results = analyze(data)
    figure_path = output_dir / "figures" / "mimo-spectra.png"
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
        description="Run Chapter 2 Simulation 08."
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
