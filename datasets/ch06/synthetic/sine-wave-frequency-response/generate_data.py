#!/usr/bin/env python3
"""Generate sine-wave records for Chapter 6 Section 6.2."""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np


COMMON_DIR = (
    Path(__file__).resolve().parents[4]
    / "chapters"
    / "06-nonparametric-time-and-frequency-domain-methods"
    / "simulations"
)
sys.path.insert(0, str(COMMON_DIR))

from common import repository_reference, save_json, simulate_example_6_1  # noqa: E402


def generate_dataset(output_dir: Path) -> dict[str, object]:
    """Generate noisy cosine experiments at several frequencies."""

    output_dir.mkdir(parents=True, exist_ok=True)
    frequencies = np.array([0.10, 0.30, 0.60, 1.00, 1.40])
    n_samples = 1200
    burn_in = 200
    seed = 6303
    rng = np.random.default_rng(seed)
    time_all = np.arange(n_samples + burn_in, dtype=float)
    input_all = np.cos(frequencies[:, None] * time_all[None, :])
    noise_all = rng.standard_normal(input_all.shape)
    output_all = np.vstack(
        [
            simulate_example_6_1(input_all[index], noise_all[index])
            for index in range(len(frequencies))
        ]
    )
    time = time_all[burn_in:]
    input_signal = input_all[:, burn_in:]
    output_signal = output_all[:, burn_in:]
    innovation = noise_all[:, burn_in:]

    np.savez_compressed(
        output_dir / "data.npz",
        frequencies=frequencies,
        time=time,
        u=input_signal,
        y=output_signal,
        e=innovation,
        noise_variance=np.array(1.0),
        burn_in=np.array(burn_in),
    )
    metadata: dict[str, object] = {
        "experiment": "Chapter 6 Section 6.2: sine-wave frequency-response analysis",
        "system_equation": "y(t)-1.55 y(t-1)+0.7 y(t-2)=u(t-1)+0.5 u(t-2)+e(t)",
        "frequencies_rad_per_sample": frequencies.tolist(),
        "n_samples_per_frequency": n_samples,
        "burn_in": burn_in,
        "noise_variance": 1.0,
        "seed": seed,
        "files": {
            "dataset": repository_reference(output_dir / "data.npz"),
            "generator": repository_reference(Path(__file__)),
        },
    }
    save_json(output_dir / "metadata.json", metadata)
    return metadata


if __name__ == "__main__":
    destination = Path(__file__).resolve().parent
    generate_dataset(destination)
    print(f"Generated {destination / 'data.npz'}")

