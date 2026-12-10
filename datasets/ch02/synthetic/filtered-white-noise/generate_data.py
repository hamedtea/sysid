#!/usr/bin/env python3
"""Generate the stochastic dataset for the filtered-white-noise experiment."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np


DEFAULT_PARAMETERS = {
    "n_samples": 4096,
    "sample_period": 1.0,
    "burn_in": 1000,
    "seed": 42,
    "noise_variance": 0.25,
    "filter_pole": 0.7,
}


def generate_dataset(
    output_dir: Path,
    parameters: dict[str, float | int] | None = None,
) -> dict[str, object]:
    """Generate white noise and filter it through H(q)."""

    config = dict(DEFAULT_PARAMETERS)
    if parameters is not None:
        config.update(parameters)

    output_dir.mkdir(parents=True, exist_ok=True)

    n_samples = int(config["n_samples"])
    sample_period = float(config["sample_period"])
    burn_in = int(config["burn_in"])
    seed = int(config["seed"])
    noise_variance = float(config["noise_variance"])
    filter_pole = float(config["filter_pole"])

    rng = np.random.default_rng(seed)
    total_samples = n_samples + burn_in
    white_noise_all = np.sqrt(noise_variance) * rng.standard_normal(
        total_samples
    )
    filtered_all = np.zeros(total_samples, dtype=float)
    for index in range(total_samples):
        previous = filtered_all[index - 1] if index > 0 else 0.0
        filtered_all[index] = (
            filter_pole * previous + white_noise_all[index]
        )

    retained = slice(burn_in, None)
    k = np.arange(n_samples, dtype=int)
    time = sample_period * k
    white_noise = white_noise_all[retained]
    filtered_noise = filtered_all[retained]

    np.savez_compressed(
        output_dir / "data.npz",
        k=k,
        t=time,
        e=white_noise,
        v=filtered_noise,
        n_samples=n_samples,
        sample_period=sample_period,
        burn_in=burn_in,
        seed=seed,
        noise_variance=noise_variance,
        filter_pole=filter_pole,
    )

    theoretical_variance = noise_variance / (1.0 - filter_pole**2)
    metadata: dict[str, object] = {
        "experiment": "Chapter 2 Simulation 05: filtered white noise",
        "equation": "(2.70)",
        "deterministic_generation": False,
        "random_seed": seed,
        "white_noise": {
            "distribution": "Gaussian",
            "variance": noise_variance,
        },
        "filter": {
            "transfer_function": (
                "H(q) = 1 / (1 - 0.7 q^(-1))"
            ),
            "difference_equation": (
                "v(k) = 0.7 v(k-1) + e(k)"
            ),
            "pole": filter_pole,
        },
        "sampling": {
            "sample_period": sample_period,
            "n_samples": n_samples,
            "burn_in": burn_in,
        },
        "theoretical_variance_of_v": theoretical_variance,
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
        description="Generate the Chapter 2 filtered-white-noise dataset."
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
