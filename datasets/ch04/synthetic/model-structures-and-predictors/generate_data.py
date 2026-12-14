#!/usr/bin/env python3
"""Generate data for Chapter 4 Simulation 01."""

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

from common import filter_rational, generate_input, save_json  # noqa: E402


def generate_dataset(output_dir: Path) -> dict[str, object]:
    """Generate one record from a true Box–Jenkins-type model."""

    output_dir.mkdir(parents=True, exist_ok=True)
    n_samples = 1600
    burn_in = 200
    seed = 4101
    noise_variance = 0.16
    true = {
        "A": np.array([1.0]),
        "B": np.array([0.0, 0.8]),
        "C": np.array([1.0, 0.25]),
        "D": np.array([1.0, -0.55]),
        "F": np.array([1.0, -0.65]),
    }

    total_samples = n_samples + burn_in
    k_all = np.arange(-burn_in, n_samples, dtype=int)
    input_rng = np.random.default_rng(seed + 1)
    innovation_rng = np.random.default_rng(seed)
    u_all = generate_input(k_all, input_rng)
    e_all = np.sqrt(noise_variance) * innovation_rng.standard_normal(total_samples)
    y_clean_all = filter_rational(u_all, true["B"], true["F"])
    disturbance_all = filter_rational(e_all, true["C"], true["D"])
    y_all = y_clean_all + disturbance_all

    retained = slice(burn_in, None)
    np.savez_compressed(
        output_dir / "data.npz",
        k=k_all[retained],
        t=k_all[retained].astype(float),
        u=u_all[retained],
        e=e_all[retained],
        y_clean=y_clean_all[retained],
        v=disturbance_all[retained],
        y=y_all[retained],
        A_true=true["A"],
        B_true=true["B"],
        C_true=true["C"],
        D_true=true["D"],
        F_true=true["F"],
        n_samples=n_samples,
        burn_in=burn_in,
        seed=seed,
        noise_variance=noise_variance,
    )

    metadata: dict[str, object] = {
        "experiment": "Chapter 4 Simulation 01: model structures and predictors",
        "equations": "(4.4)--(4.45)",
        "true_structure": "Box-Jenkins",
        "true_model": {
            "G(q)": "B(q) / F(q)",
            "H(q)": "C(q) / D(q)",
            "B": [0.0, 0.8],
            "F": [1.0, -0.65],
            "C": [1.0, 0.25],
            "D": [1.0, -0.55],
        },
        "parameters": {
            "n_samples": n_samples,
            "burn_in": burn_in,
            "seed": seed,
            "noise_variance": noise_variance,
        },
        "files": {"data": "data.npz", "generator": "generate_data.py"},
    }
    save_json(output_dir / "metadata.json", metadata)
    return metadata


def main() -> int:
    import argparse

    parser = argparse.ArgumentParser(
        description="Generate the Chapter 4 model-structure dataset."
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
