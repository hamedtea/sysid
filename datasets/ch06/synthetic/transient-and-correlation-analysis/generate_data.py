#!/usr/bin/env python3
"""Generate pulse, step, and white-noise records for Chapter 6 Section 6.1."""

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
    """Generate records for equations (6.2)-(6.11)."""

    output_dir.mkdir(parents=True, exist_ok=True)
    rng = np.random.default_rng(6202)

    n_transient = 300
    pulse_input = np.zeros(n_transient)
    pulse_input[0] = 1.0
    pulse_noise = rng.standard_normal(n_transient)
    pulse_output = simulate_example_6_1(pulse_input, pulse_noise)
    pulse_clean = simulate_example_6_1(pulse_input, np.zeros(n_transient))

    step_input = np.ones(n_transient)
    step_noise = rng.standard_normal(n_transient)
    step_output = simulate_example_6_1(step_input, step_noise)
    step_clean = simulate_example_6_1(step_input, np.zeros(n_transient))

    n_white = 2000
    burn_in = 200
    white_input_all = rng.standard_normal(n_white + burn_in)
    white_noise_all = rng.standard_normal(n_white + burn_in)
    white_output_all = simulate_example_6_1(white_input_all, white_noise_all)
    white_input = white_input_all[burn_in:]
    white_output = white_output_all[burn_in:]
    white_noise = white_noise_all[burn_in:]

    np.savez_compressed(
        output_dir / "data.npz",
        pulse_input=pulse_input,
        pulse_output=pulse_output,
        pulse_clean=pulse_clean,
        step_input=step_input,
        step_output=step_output,
        step_clean=step_clean,
        white_input=white_input,
        white_output=white_output,
        white_noise=white_noise,
        burn_in=np.array(burn_in),
        noise_variance=np.array(1.0),
    )
    metadata: dict[str, object] = {
        "experiment": "Chapter 6 Section 6.1: transient and correlation analysis",
        "system_equation": "y(t)-1.55 y(t-1)+0.7 y(t-2)=u(t-1)+0.5 u(t-2)+e(t)",
        "pulse": "unit pulse at t=0",
        "step": "unit step",
        "white_input": "independent standard Gaussian input",
        "noise_variance": 1.0,
        "seed": 6202,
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

