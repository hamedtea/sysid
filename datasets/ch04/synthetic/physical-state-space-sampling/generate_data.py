#!/usr/bin/env python3
"""Generate data for Chapter 4 Simulation 02."""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np


COMMON_DIR = (
    Path(__file__).resolve().parents[4]
    / "chapters"
    / "04-models-of-linear-time-invariant-systems"
    / "simulations"
)
sys.path.insert(0, str(COMMON_DIR))

from common import (  # noqa: E402
    euler_discretization,
    exact_zero_order_hold,
    generate_input,
    save_json,
    simulate_state_space,
)


def generate_dataset(output_dir: Path) -> dict[str, object]:
    """Generate exact and Euler sampled responses of a physical model."""

    output_dir.mkdir(parents=True, exist_ok=True)
    n_samples = 300
    seed = 4202
    sample_periods = (0.1, 0.5)
    k = np.arange(n_samples, dtype=int)
    rng = np.random.default_rng(seed)
    u = generate_input(k, rng)

    # A normalized DC-motor-style model with angle and angular velocity states.
    # R_a=2, k_e=k_a=1, J=1, and f=0.4 give omega_dot=-0.9 omega+0.5 u.
    F = np.array([[0.0, 1.0], [0.0, -0.9]])
    G = np.array([[0.0], [0.5]])
    C = np.array([[1.0, 0.0]])

    arrays: dict[str, np.ndarray] = {
        "k": k,
        "u": u,
        "F": F,
        "G": G,
        "C": C,
    }
    metadata_periods: dict[str, object] = {}
    for period in sample_periods:
        tag = str(period).replace(".", "p")
        A_exact, B_exact = exact_zero_order_hold(F, G, period)
        A_euler, B_euler = euler_discretization(F, G, period)
        x_exact, y_exact = simulate_state_space(
            A_exact, B_exact, C, u
        )
        x_euler, y_euler = simulate_state_space(
            A_euler, B_euler, C, u
        )
        arrays.update(
            {
                f"t_{tag}": period * k,
                f"A_exact_{tag}": A_exact,
                f"B_exact_{tag}": B_exact,
                f"A_euler_{tag}": A_euler,
                f"B_euler_{tag}": B_euler,
                f"x_exact_{tag}": x_exact,
                f"y_exact_{tag}": y_exact[:, 0],
                f"x_euler_{tag}": x_euler,
                f"y_euler_{tag}": y_euler[:, 0],
            }
        )
        metadata_periods[str(period)] = {
            "tag": tag,
            "exact_matrix_exponential": "A_d=expm(F*T)",
            "exact_input_matrix": "B_d=integral_0^T exp(F*tau)G dtau",
            "Euler": "A_d=I+F*T, B_d=G*T",
        }

    arrays.update(
        {
            "n_samples": np.array(n_samples),
            "seed": np.array(seed),
        }
    )
    np.savez_compressed(output_dir / "data.npz", **arrays)
    metadata: dict[str, object] = {
        "experiment": "Chapter 4 Simulation 02: physical state-space sampling",
        "equations": "(4.59)--(4.79)",
        "physical_model": {
            "interpretation": "normalized DC-motor-style angle and angular velocity",
            "F": F.tolist(),
            "G": G.tolist(),
            "C": C.tolist(),
            "parameters": {
                "R_a": 2.0,
                "k_e": 1.0,
                "k_a": 1.0,
                "J": 1.0,
                "friction": 0.4,
            },
        },
        "parameters": {
            "n_samples": n_samples,
            "seed": seed,
            "sample_periods": list(sample_periods),
        },
        "periods": metadata_periods,
        "files": {"data": "data.npz", "generator": "generate_data.py"},
    }
    save_json(output_dir / "metadata.json", metadata)
    return metadata


def main() -> int:
    import argparse

    parser = argparse.ArgumentParser(
        description="Generate the Chapter 4 state-space sampling dataset."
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
