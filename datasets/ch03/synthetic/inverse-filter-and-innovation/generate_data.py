#!/usr/bin/env python3
"""Generate data for inverse filtering and innovation recovery."""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np


COMMON_DIR = (
    Path(__file__).resolve().parents[4]
    / "chapters"
    / "03-simulation-prediction-control"
    / "simulations"
)
sys.path.insert(0, str(COMMON_DIR))

from common import (  # noqa: E402
    filter_noise_ar1,
    inverse_filter_noise_ar1,
    make_config,
    save_json,
)


def generate_dataset(
    output_dir: Path,
    parameters: dict[str, float | int] | None = None,
) -> dict[str, object]:
    """Generate minimum-phase and non-minimum-phase noise records."""

    output_dir.mkdir(parents=True, exist_ok=True)
    config = make_config(
        {
            "n_samples": 512,
            "burn_in": 128,
            "seed": 2027,
            "h_pole": 0.7,
            "zero_nonminimum": 1.2,
            **(parameters or {}),
        }
    )
    n_samples = int(config["n_samples"])
    burn_in = int(config["burn_in"])
    sample_period = float(config["sample_period"])
    seed = int(config["seed"])
    noise_variance = float(config["noise_variance"])
    h_pole = float(config["h_pole"])
    zero_nonminimum = float(config["zero_nonminimum"])

    rng = np.random.default_rng(seed)
    total_samples = n_samples + burn_in
    e_all = np.sqrt(noise_variance) * rng.standard_normal(total_samples)
    v_min_all = filter_noise_ar1(e_all, h_pole, zero=0.0)
    v_nonmin_all = filter_noise_ar1(
        e_all, h_pole, zero=zero_nonminimum
    )
    recovered_min_all = inverse_filter_noise_ar1(
        v_min_all, h_pole, zero=0.0
    )
    recovered_nonmin_all = inverse_filter_noise_ar1(
        v_nonmin_all, h_pole, zero=zero_nonminimum
    )

    retained = slice(burn_in, None)
    k = np.arange(n_samples, dtype=int)
    np.savez_compressed(
        output_dir / "data.npz",
        k=k,
        t=sample_period * k,
        e=e_all[retained],
        v_minimum_phase=v_min_all[retained],
        e_recovered_minimum_phase=recovered_min_all[retained],
        v_nonminimum_phase=v_nonmin_all[retained],
        e_recovered_nonminimum_phase=recovered_nonmin_all[retained],
        n_samples=n_samples,
        sample_period=sample_period,
        burn_in=burn_in,
        seed=seed,
        noise_variance=noise_variance,
        h_pole=h_pole,
        zero_nonminimum=zero_nonminimum,
    )

    metadata: dict[str, object] = {
        "experiment": (
            "Chapter 3 Simulation 02: inverse filter and innovation recovery"
        ),
        "equations": "(3.4)--(3.11)",
        "innovation": {
            "distribution": "Gaussian",
            "variance": noise_variance,
        },
        "minimum_phase_filter": {
            "H(q)": "1 / (1 - 0.7 q^(-1))",
            "pole": h_pole,
            "zero": 0.0,
            "inverse": "1 - 0.7 q^(-1)",
        },
        "nonminimum_phase_filter": {
            "H(q)": (
                f"(1 - {zero_nonminimum} q^(-1)) "
                "/ (1 - 0.7 q^(-1))"
            ),
            "pole": h_pole,
            "zero": zero_nonminimum,
            "inverse": (
                f"(1 - 0.7 q^(-1)) / "
                f"(1 - {zero_nonminimum} q^(-1))"
            ),
        },
        "parameters": {
            "n_samples": n_samples,
            "sample_period": sample_period,
            "burn_in": burn_in,
            "seed": seed,
        },
        "files": {"data": "data.npz", "generator": "generate_data.py"},
    }
    save_json(output_dir / "metadata.json", metadata)
    return metadata


def main() -> int:
    import argparse

    parser = argparse.ArgumentParser(
        description="Generate the inverse-filter Chapter 3 dataset."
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
