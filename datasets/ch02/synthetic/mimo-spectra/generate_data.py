#!/usr/bin/env python3
"""Generate a two-input, two-output stochastic system."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np


DEFAULT_PARAMETERS = {
    "n_samples": 8192,
    "sample_period": 1.0,
    "burn_in": 1000,
    "seed": 10,
}


def filter_first_order(
    signal: np.ndarray,
    pole: float,
    delayed_gain: float,
    direct_gain: float = 0.0,
) -> np.ndarray:
    """Apply direct_gain + delayed_gain q^-1/(1-pole q^-1)."""

    output = np.zeros(len(signal), dtype=float)
    for index in range(len(signal)):
        previous = output[index - 1] if index > 0 else 0.0
        delayed = signal[index - 1] if index > 0 else 0.0
        output[index] = (
            pole * previous
            + direct_gain * signal[index]
            + delayed_gain * delayed
        )
    return output


def generate_dataset(
    output_dir: Path,
    parameters: dict[str, float | int] | None = None,
) -> dict[str, object]:
    """Generate input, disturbance, and output vectors."""

    config = dict(DEFAULT_PARAMETERS)
    if parameters is not None:
        config.update(parameters)
    output_dir.mkdir(parents=True, exist_ok=True)

    n_samples = int(config["n_samples"])
    sample_period = float(config["sample_period"])
    burn_in = int(config["burn_in"])
    seed = int(config["seed"])
    total_samples = n_samples + burn_in

    lambda_u = np.array([[1.0, 0.2], [0.2, 0.7]], dtype=float)
    lambda_e = np.array([[0.25, 0.05], [0.05, 0.16]], dtype=float)
    rng = np.random.default_rng(seed)
    input_all = rng.standard_normal((total_samples, 2)) @ np.linalg.cholesky(
        lambda_u
    ).T
    disturbance_all = rng.standard_normal(
        (total_samples, 2)
    ) @ np.linalg.cholesky(lambda_e).T

    clean_all = np.column_stack(
        [
            filter_first_order(input_all[:, 0], 0.5, 0.7)
            + filter_first_order(input_all[:, 1], 0.4, 0.2),
            filter_first_order(input_all[:, 0], 0.3, -0.1)
            + filter_first_order(input_all[:, 1], 0.6, 0.6),
        ]
    )
    disturbance_output_all = np.column_stack(
        [
            filter_first_order(
                disturbance_all[:, 0], 0.4, 0.0, direct_gain=1.0
            )
            + filter_first_order(disturbance_all[:, 1], 0.3, 0.15),
            filter_first_order(disturbance_all[:, 0], 0.2, 0.1)
            + filter_first_order(
                disturbance_all[:, 1], 0.5, 0.0, direct_gain=1.0
            ),
        ]
    )
    output_all = clean_all + disturbance_output_all

    retained = slice(burn_in, None)
    k = np.arange(n_samples, dtype=int)
    input_signal = input_all[retained]
    disturbance = disturbance_all[retained]
    clean_output = clean_all[retained]
    disturbance_output = disturbance_output_all[retained]
    output = output_all[retained]

    np.savez_compressed(
        output_dir / "data.npz",
        k=k,
        t=sample_period * k,
        u=input_signal,
        e=disturbance,
        y0=clean_output,
        v=disturbance_output,
        y=output,
        lambda_u=lambda_u,
        lambda_e=lambda_e,
        n_samples=n_samples,
        sample_period=sample_period,
        burn_in=burn_in,
        seed=seed,
    )

    metadata: dict[str, object] = {
        "experiment": "Chapter 2 Simulation 08: MIMO spectra",
        "equations": "(2.88)--(2.96)",
        "dimensions": {"inputs": 2, "outputs": 2},
        "random_seed": seed,
        "covariances": {
            "Lambda_u": lambda_u.tolist(),
            "Lambda_e": lambda_e.tolist(),
        },
        "transfer_matrices": {
            "G": [
                [
                    "0.7 q^(-1)/(1 - 0.5 q^(-1))",
                    "0.2 q^(-1)/(1 - 0.4 q^(-1))",
                ],
                [
                    "-0.1 q^(-1)/(1 - 0.3 q^(-1))",
                    "0.6 q^(-1)/(1 - 0.6 q^(-1))",
                ],
            ],
            "H": [
                [
                    "1/(1 - 0.4 q^(-1))",
                    "0.15 q^(-1)/(1 - 0.3 q^(-1))",
                ],
                [
                    "0.1 q^(-1)/(1 - 0.2 q^(-1))",
                    "1/(1 - 0.5 q^(-1))",
                ],
            ],
        },
        "record": {
            "n_samples": n_samples,
            "burn_in": burn_in,
            "sample_period": sample_period,
        },
        "files": {
            "data": "data.npz",
            "generator": "generate_data.py",
        },
    }
    (output_dir / "metadata.json").write_text(
        json.dumps(metadata, indent=2) + "\n", encoding="utf-8"
    )
    return metadata


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Generate the Chapter 2 MIMO spectra dataset."
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path(__file__).resolve().parent,
    )
    args = parser.parse_args()
    generate_dataset(args.output_dir)
    print(f"Generated {args.output_dir / 'data.npz'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
