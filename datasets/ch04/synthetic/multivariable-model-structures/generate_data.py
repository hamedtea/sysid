#!/usr/bin/env python3
"""Generate data for Chapter 4 Simulation 05."""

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

from common import block_hankel, generate_input, save_json  # noqa: E402


def generate_dataset(output_dir: Path) -> dict[str, object]:
    """Generate a two-output, one-input multivariable ARX record."""

    output_dir.mkdir(parents=True, exist_ok=True)
    n_samples = 2200
    burn_in = 300
    seed = 4505
    rng = np.random.default_rng(seed)
    k_all = np.arange(-burn_in, n_samples, dtype=int)
    u_all = generate_input(k_all, rng)

    A1 = np.array([[-0.55, 0.12], [0.08, -0.40]])
    A_state = -A1
    B1 = np.array([[0.80], [0.35]])
    C = np.eye(2)
    noise_covariance = np.array([[0.08, 0.025], [0.025, 0.06]])
    innovations_all = rng.multivariate_normal(
        mean=np.zeros(2),
        cov=noise_covariance,
        size=n_samples + burn_in,
    )
    output_all = np.zeros((n_samples + burn_in, 2))
    for index in range(n_samples + burn_in):
        previous_output = output_all[index - 1] if index > 0 else np.zeros(2)
        previous_input = u_all[index - 1] if index > 0 else 0.0
        output_all[index] = (
            -A1 @ previous_output
            + B1[:, 0] * previous_input
            + innovations_all[index]
        )

    retained = slice(burn_in, None)
    markov_blocks = []
    current = B1.copy()
    for _ in range(5):
        markov_blocks.append(current.copy())
        current = A_state @ current
    hankel = block_hankel(markov_blocks, rows=2, columns=3)
    np.savez_compressed(
        output_dir / "data.npz",
        k=k_all[retained],
        t=k_all[retained].astype(float),
        u=u_all[retained],
        y=output_all[retained],
        e=innovations_all[retained],
        A1=A1,
        A_state=A_state,
        B1=B1,
        C=C,
        noise_covariance=noise_covariance,
        markov_blocks=np.stack(markov_blocks),
        hankel=hankel,
        n_samples=n_samples,
        burn_in=burn_in,
        seed=seed,
    )
    metadata: dict[str, object] = {
        "experiment": "Chapter 4 Simulation 05: multivariable model structures",
        "equations": "(4.49)--(4.58), Appendix 4A",
        "model": {
            "equation": "y(t)=-A1*y(t-1)+B1*u(t-1)+e(t)",
            "A1": A1.tolist(),
            "B1": B1.tolist(),
            "state_transition": A_state.tolist(),
            "output_matrix": C.tolist(),
        },
        "noise_covariance": noise_covariance.tolist(),
        "parameters": {
            "n_samples": n_samples,
            "burn_in": burn_in,
            "seed": seed,
            "n_outputs": 2,
            "n_inputs": 1,
        },
        "files": {"data": "data.npz", "generator": "generate_data.py"},
    }
    save_json(output_dir / "metadata.json", metadata)
    return metadata


def main() -> int:
    import argparse

    parser = argparse.ArgumentParser(
        description="Generate the Chapter 4 MIMO dataset."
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
