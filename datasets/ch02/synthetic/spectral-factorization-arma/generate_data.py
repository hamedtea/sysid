#!/usr/bin/env python3
"""Generate an ARMA process for the spectral-factorization experiment."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np


DEFAULT_PARAMETERS = {
    "n_samples": 8192,
    "sample_period": 1.0,
    "burn_in": 1000,
    "seed": 123,
    "noise_variance": 0.25,
    "ar_coefficient": 0.6,
    "ma_coefficient": 0.4,
}


def generate_dataset(
    output_dir: Path,
    parameters: dict[str, float | int] | None = None,
) -> dict[str, object]:
    """Generate v(k) - a v(k-1) = e(k) + c e(k-1)."""

    config = dict(DEFAULT_PARAMETERS)
    if parameters is not None:
        config.update(parameters)
    output_dir.mkdir(parents=True, exist_ok=True)

    n_samples = int(config["n_samples"])
    sample_period = float(config["sample_period"])
    burn_in = int(config["burn_in"])
    seed = int(config["seed"])
    noise_variance = float(config["noise_variance"])
    ar_coefficient = float(config["ar_coefficient"])
    ma_coefficient = float(config["ma_coefficient"])

    rng = np.random.default_rng(seed)
    total_samples = n_samples + burn_in
    e_all = np.sqrt(noise_variance) * rng.standard_normal(total_samples)
    v_all = np.zeros(total_samples, dtype=float)
    for index in range(total_samples):
        previous_v = v_all[index - 1] if index > 0 else 0.0
        previous_e = e_all[index - 1] if index > 0 else 0.0
        v_all[index] = (
            ar_coefficient * previous_v
            + e_all[index]
            + ma_coefficient * previous_e
        )

    e = e_all[burn_in:]
    v = v_all[burn_in:]
    k = np.arange(n_samples, dtype=int)

    np.savez_compressed(
        output_dir / "data.npz",
        k=k,
        t=sample_period * k,
        e=e,
        v=v,
        n_samples=n_samples,
        sample_period=sample_period,
        burn_in=burn_in,
        seed=seed,
        noise_variance=noise_variance,
        ar_coefficient=ar_coefficient,
        ma_coefficient=ma_coefficient,
    )

    metadata: dict[str, object] = {
        "experiment": "Chapter 2 Simulation 09: spectral factorization and ARMA",
        "equations": "(2.84)--(2.87)",
        "random_seed": seed,
        "arma": {
            "A(q)": "1 - 0.6 q^(-1)",
            "C(q)": "1 + 0.4 q^(-1)",
            "H(q)": "(1 + 0.4 q^(-1))/(1 - 0.6 q^(-1))",
            "difference_equation": (
                "v(k) - 0.6 v(k-1) = e(k) + 0.4 e(k-1)"
            ),
        },
        "noise_variance": noise_variance,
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
        description="Generate the Chapter 2 ARMA dataset."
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
