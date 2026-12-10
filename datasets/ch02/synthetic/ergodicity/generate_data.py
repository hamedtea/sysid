#!/usr/bin/env python3
"""Generate one long filtered-noise realization for ergodicity tests."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np


DEFAULT_PARAMETERS = {
    "n_samples": 16384,
    "sample_period": 1.0,
    "burn_in": 1000,
    "seed": 7,
    "noise_variance": 0.25,
    "filter_pole": 0.7,
    "max_lag": 20,
}


def generate_dataset(
    output_dir: Path,
    parameters: dict[str, float | int] | None = None,
) -> dict[str, object]:
    """Generate a long realization and record prefix lengths."""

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
    max_lag = int(config["max_lag"])

    rng = np.random.default_rng(seed)
    total_samples = n_samples + burn_in
    e_all = np.sqrt(noise_variance) * rng.standard_normal(total_samples)
    v_all = np.zeros(total_samples, dtype=float)
    for index in range(total_samples):
        previous = v_all[index - 1] if index > 0 else 0.0
        v_all[index] = filter_pole * previous + e_all[index]

    e = e_all[burn_in:]
    v = v_all[burn_in:]
    lengths = np.array(
        [256, 512, 1024, 2048, 4096, 8192, n_samples],
        dtype=int,
    )
    lengths = lengths[lengths <= n_samples]
    k = np.arange(n_samples, dtype=int)

    np.savez_compressed(
        output_dir / "data.npz",
        k=k,
        t=sample_period * k,
        e=e,
        v=v,
        lengths=lengths,
        max_lag=max_lag,
        n_samples=n_samples,
        sample_period=sample_period,
        burn_in=burn_in,
        seed=seed,
        noise_variance=noise_variance,
        filter_pole=filter_pole,
    )

    theoretical_variance = noise_variance / (1.0 - filter_pole**2)
    metadata: dict[str, object] = {
        "experiment": "Chapter 2 Simulation 07: ergodicity",
        "theorem": "Theorem 2.3, equations (2.86)--(2.87)",
        "random_seed": seed,
        "model": {
            "filter": "H(q) = 1 / (1 - 0.7 q^(-1))",
            "noise_variance": noise_variance,
            "pole": filter_pole,
            "theoretical_variance": theoretical_variance,
        },
        "record": {
            "n_samples": n_samples,
            "burn_in": burn_in,
            "prefix_lengths": lengths.tolist(),
            "max_lag": max_lag,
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
        description="Generate the Chapter 2 ergodicity dataset."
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
