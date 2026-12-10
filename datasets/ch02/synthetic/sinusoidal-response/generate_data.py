#!/usr/bin/env python3
"""Generate the deterministic dataset for Chapter 2, Simulation 02."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np


DEFAULT_PARAMETERS = {
    "amplitude": 1.0,
    "input_phase": 0.0,
    "system_gain": 0.8,
    "system_pole": 0.6,
    "sample_period": 1.0,
    "n_samples": 2048,
    "dft_bin": 64,
    "burn_in": 200,
}


def frequency_response(
    omega: float, system_gain: float, system_pole: float
) -> complex:
    """Evaluate G(exp(i omega)) for b q^-1 / (1 - a q^-1)."""

    return (
        system_gain * np.exp(-1j * omega)
        / (1.0 - system_pole * np.exp(-1j * omega))
    )


def generate_dataset(
    output_dir: Path,
    parameters: dict[str, float | int] | None = None,
) -> dict[str, object]:
    """Generate and save one steady-state sinusoidal experiment."""

    config = dict(DEFAULT_PARAMETERS)
    if parameters is not None:
        config.update(parameters)

    output_dir.mkdir(parents=True, exist_ok=True)

    amplitude = float(config["amplitude"])
    input_phase = float(config["input_phase"])
    system_gain = float(config["system_gain"])
    system_pole = float(config["system_pole"])
    sample_period = float(config["sample_period"])
    n_samples = int(config["n_samples"])
    dft_bin = int(config["dft_bin"])
    burn_in = int(config["burn_in"])

    if not 0 < dft_bin < n_samples // 2:
        raise ValueError("dft_bin must lie strictly between 0 and N/2")

    omega0 = 2.0 * np.pi * dft_bin / n_samples
    k_all = np.arange(-burn_in, n_samples, dtype=int)
    t_all = sample_period * k_all
    u_all = amplitude * np.cos(omega0 * k_all + input_phase)

    y_all = np.zeros_like(u_all, dtype=float)
    for index in range(1, len(u_all)):
        y_all[index] = (
            system_pole * y_all[index - 1]
            + system_gain * u_all[index - 1]
        )

    transfer_at_omega0 = frequency_response(
        omega0, system_gain, system_pole
    )
    steady_output_all = amplitude * np.abs(transfer_at_omega0) * np.cos(
        omega0 * k_all
        + input_phase
        + np.angle(transfer_at_omega0)
    )

    retained = slice(burn_in, None)
    k = k_all[retained]
    time = t_all[retained]
    input_signal = u_all[retained]
    output_signal = y_all[retained]
    steady_output = steady_output_all[retained]

    data_path = output_dir / "data.npz"
    np.savez_compressed(
        data_path,
        k=k,
        t=time,
        u=input_signal,
        y=output_signal,
        y_steady=steady_output,
        omega0=omega0,
        dft_bin=dft_bin,
        sample_period=sample_period,
        amplitude=amplitude,
        input_phase=input_phase,
        system_gain=system_gain,
        system_pole=system_pole,
        n_samples=n_samples,
        burn_in=burn_in,
    )

    metadata: dict[str, object] = {
        "experiment": "Chapter 2 Simulation 02: sinusoidal response",
        "equations": "(2.32)--(2.36)",
        "deterministic": True,
        "system": {
            "transfer_function": (
                "G(q) = 0.8 q^(-1) / (1 - 0.6 q^(-1))"
            ),
            "difference_equation": (
                "y(k) = 0.6 y(k-1) + 0.8 u(k-1)"
            ),
            "gain": system_gain,
            "pole": system_pole,
        },
        "input": {
            "signal": "u(k) = A cos(omega0 k + phi_u)",
            "amplitude": amplitude,
            "phase": input_phase,
            "dft_bin": dft_bin,
            "omega0_rad_per_sample": omega0,
        },
        "sampling": {
            "sample_period": sample_period,
            "n_samples": n_samples,
            "burn_in": burn_in,
        },
        "files": {
            "data": "data.npz",
            "generator": "generate_data.py",
        },
    }
    metadata_path = output_dir / "metadata.json"
    metadata_path.write_text(
        json.dumps(metadata, indent=2) + "\n", encoding="utf-8"
    )
    return metadata


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Generate the Chapter 2 sinusoidal-response dataset."
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path(__file__).resolve().parent,
        help="directory in which data.npz and metadata.json are saved",
    )
    args = parser.parse_args()
    generate_dataset(args.output_dir)
    print(f"Generated {args.output_dir / 'data.npz'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
