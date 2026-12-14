#!/usr/bin/env python3
"""Generate the input-output record for Ljung's Example 6.1."""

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

from common import (  # noqa: E402
    prbs_signal,
    repository_reference,
    save_json,
    simulate_example_6_1,
)


def generate_dataset(output_dir: Path) -> dict[str, object]:
    """Generate a reproducible 1000-sample PRBS experiment."""

    output_dir.mkdir(parents=True, exist_ok=True)
    n_samples = 1000
    burn_in = 200
    noise_seed = 6101
    total_samples = n_samples + burn_in
    rng = np.random.default_rng(noise_seed)
    input_all = prbs_signal(total_samples)
    innovation_all = rng.standard_normal(total_samples)
    output_all = simulate_example_6_1(input_all, innovation_all)

    input_signal = input_all[burn_in:]
    output_signal = output_all[burn_in:]
    innovation = innovation_all[burn_in:]
    np.savez_compressed(
        output_dir / "data.npz",
        u=input_signal,
        y=output_signal,
        e=innovation,
        n_samples=np.array(n_samples),
        burn_in=np.array(burn_in),
        noise_variance=np.array(1.0),
        noise_seed=np.array(noise_seed),
        denominator=np.array([1.0, -1.55, 0.70]),
        numerator=np.array([0.0, 1.0, 0.50]),
    )
    metadata: dict[str, object] = {
        "experiment": "Ljung (1999), Example 6.1",
        "chapter": 6,
        "equation": "y(t)-1.55 y(t-1)+0.7 y(t-2)=u(t-1)+0.5 u(t-2)+e(t)",
        "noise": "white noise with variance 1",
        "input": "seven-bit maximal-length PRBS with levels -1 and +1",
        "prbs_initial_state": "0x7F",
        "n_samples": n_samples,
        "burn_in": burn_in,
        "noise_seed": noise_seed,
        "note": (
            "The book specifies a PRBS experiment but does not publish the exact "
            "PRBS phase or noise realization; this deterministic realization "
            "reproduces the example's method and qualitative behavior."
        ),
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

