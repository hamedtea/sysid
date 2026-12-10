#!/usr/bin/env python3
"""Generate a deterministic-plus-stochastic signal."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np


DEFAULT_PARAMETERS = {
    "n_samples": 8192,
    "sample_period": 1.0,
    "burn_in": 1000,
    "seed": 321,
    "noise_variance": 0.25,
    "noise_filter_pole": 0.7,
    "deterministic_amplitude": 1.0,
    "deterministic_bin": 128,
    "deterministic_phase": 0.2,
    "n_segments": 16,
}


def generate_dataset(
    output_dir: Path,
    parameters: dict[str, float | int] | None = None,
) -> dict[str, object]:
    """Generate s(k) = u(k) + v(k) with independent components."""

    config = dict(DEFAULT_PARAMETERS)
    if parameters is not None:
        config.update(parameters)
    output_dir.mkdir(parents=True, exist_ok=True)

    n_samples = int(config["n_samples"])
    sample_period = float(config["sample_period"])
    burn_in = int(config["burn_in"])
    seed = int(config["seed"])
    noise_variance = float(config["noise_variance"])
    noise_filter_pole = float(config["noise_filter_pole"])
    deterministic_amplitude = float(config["deterministic_amplitude"])
    deterministic_bin = int(config["deterministic_bin"])
    deterministic_phase = float(config["deterministic_phase"])
    n_segments = int(config["n_segments"])

    rng = np.random.default_rng(seed)
    total_samples = n_samples + burn_in
    k_all = np.arange(-burn_in, n_samples, dtype=int)
    omega0 = 2.0 * np.pi * deterministic_bin / n_samples
    deterministic_all = deterministic_amplitude * np.cos(
        omega0 * k_all + deterministic_phase
    )
    e_all = np.sqrt(noise_variance) * rng.standard_normal(
        total_samples
    )
    filtered_all = np.zeros(total_samples, dtype=float)
    for index in range(total_samples):
        previous = filtered_all[index - 1] if index > 0 else 0.0
        filtered_all[index] = (
            noise_filter_pole * previous + e_all[index]
        )

    retained = slice(burn_in, None)
    k = np.arange(n_samples, dtype=int)
    u = deterministic_all[retained]
    e = e_all[retained]
    v = filtered_all[retained]
    signal = u + v

    np.savez_compressed(
        output_dir / "data.npz",
        k=k,
        t=sample_period * k,
        u=u,
        e=e,
        v=v,
        s=signal,
        omega0=omega0,
        n_samples=n_samples,
        sample_period=sample_period,
        burn_in=burn_in,
        seed=seed,
        noise_variance=noise_variance,
        noise_filter_pole=noise_filter_pole,
        deterministic_amplitude=deterministic_amplitude,
        deterministic_bin=deterministic_bin,
        deterministic_phase=deterministic_phase,
        n_segments=n_segments,
    )

    metadata: dict[str, object] = {
        "experiment": (
            "Chapter 2 Simulation 10: mixed deterministic and "
            "stochastic signal"
        ),
        "equations": "(2.69)--(2.73), especially (2.71)--(2.73)",
        "random_seed": seed,
        "model": {
            "signal": "s(k) = u(k) + v(k)",
            "deterministic_component": (
                "u(k) = A cos(omega0 k + phase)"
            ),
            "stochastic_component": (
                "v(k) = 1/(1 - 0.7 q^(-1)) e(k)"
            ),
        },
        "record": {
            "n_samples": n_samples,
            "burn_in": burn_in,
            "n_segments": n_segments,
            "sample_period": sample_period,
            "deterministic_bin": deterministic_bin,
            "omega0_rad_per_sample": omega0,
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
        description="Generate the mixed-signal Chapter 2 dataset."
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
