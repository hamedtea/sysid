#!/usr/bin/env python3
"""Generate periodic and stochastic input records for Chapter 6 Section 6.3."""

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
    """Generate equal-length periodic-PRBS and stochastic-binary records."""

    output_dir.mkdir(parents=True, exist_ok=True)
    n_samples = 8 * 127
    burn_in = 2 * 127
    seed = 6404
    rng = np.random.default_rng(seed)
    total_samples = n_samples + burn_in
    period = prbs_signal(127)
    periodic_input_all = np.tile(period, int(np.ceil(total_samples / 127)))[:total_samples]
    stochastic_input_all = rng.choice(np.array([-1.0, 1.0]), size=total_samples)
    periodic_noise = rng.standard_normal(total_samples)
    stochastic_noise = rng.standard_normal(total_samples)
    periodic_output_all = simulate_example_6_1(periodic_input_all, periodic_noise)
    stochastic_output_all = simulate_example_6_1(
        stochastic_input_all, stochastic_noise
    )

    np.savez_compressed(
        output_dir / "data.npz",
        u_periodic=periodic_input_all[burn_in:],
        y_periodic=periodic_output_all[burn_in:],
        e_periodic=periodic_noise[burn_in:],
        u_stochastic=stochastic_input_all[burn_in:],
        y_stochastic=stochastic_output_all[burn_in:],
        e_stochastic=stochastic_noise[burn_in:],
        n_samples=np.array(n_samples),
        burn_in=np.array(burn_in),
        period=np.array(127),
        noise_variance=np.array(1.0),
    )
    metadata: dict[str, object] = {
        "experiment": "Chapter 6 Section 6.3: periodic and stochastic ETFE",
        "system_equation": "y(t)-1.55 y(t-1)+0.7 y(t-2)=u(t-1)+0.5 u(t-2)+e(t)",
        "periodic_input": "seven-bit PRBS repeated for eight periods",
        "stochastic_input": "independent binary levels -1 and +1",
        "period": 127,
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

