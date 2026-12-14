#!/usr/bin/env python3
"""Generate an Example 6.1 record for Section 6.5."""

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

from common import prbs_signal, repository_reference, save_json, simulate_example_6_1  # noqa: E402


def generate_dataset(output_dir: Path) -> dict[str, object]:
    """Generate input, output, and known disturbance for Section 6.5."""

    output_dir.mkdir(parents=True, exist_ok=True)
    n_samples = 1000
    burn_in = 200
    seed = 6606
    rng = np.random.default_rng(seed)
    input_all = prbs_signal(n_samples + burn_in)
    equation_noise_all = rng.standard_normal(n_samples + burn_in)
    input_output_all = simulate_example_6_1(
        input_all, np.zeros(n_samples + burn_in)
    )
    disturbance_output_all = simulate_example_6_1(
        np.zeros(n_samples + burn_in), equation_noise_all
    )
    output_all = input_output_all + disturbance_output_all
    np.savez_compressed(
        output_dir / "data.npz",
        u=input_all[burn_in:],
        y=output_all[burn_in:],
        e=equation_noise_all[burn_in:],
        v=disturbance_output_all[burn_in:],
        n_samples=np.array(n_samples),
        burn_in=np.array(burn_in),
        noise_variance=np.array(1.0),
    )
    metadata: dict[str, object] = {
        "experiment": "Chapter 6 Section 6.5: disturbance spectrum and coherency",
        "system_equation": "y(t)-1.55 y(t-1)+0.7 y(t-2)=u(t-1)+0.5 u(t-2)+v(t)",
        "equation_noise": "white noise e(t) with variance 1",
        "output_disturbance": "v(t)=A(q)^(-1)e(t)",
        "n_samples": n_samples,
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

