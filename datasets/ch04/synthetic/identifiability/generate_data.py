#!/usr/bin/env python3
"""Generate frequency-grid data for Chapter 4 Simulation 04."""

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

from common import save_json  # noqa: E402


def generate_dataset(output_dir: Path) -> dict[str, object]:
    """Generate identifiable and common-factor OE parameterizations."""

    output_dir.mkdir(parents=True, exist_ok=True)
    omega = np.linspace(-np.pi, np.pi, 4096, endpoint=False)
    theta_identifiable = np.array([0.8, 0.12, -0.6])

    # Base G=(0.8 q^-1)/(1-0.6 q^-1), multiplied by 1+0.25 q^-1.
    # The common-factor structure has the same transfer function but one
    # redundant numerator/denominator direction.
    theta_common = np.array([0.8, 0.2, -0.35, -0.15])
    theta_base = np.array([0.8, 0.0, -0.6])
    np.savez_compressed(
        output_dir / "data.npz",
        omega=omega,
        theta_identifiable=theta_identifiable,
        theta_common=theta_common,
        theta_base=theta_base,
    )
    metadata: dict[str, object] = {
        "experiment": "Chapter 4 Simulation 04: local identifiability",
        "equations": "(4.106)--(4.142), Problem 4G.4",
        "identifiable_structure": {
            "type": "OE",
            "parameterization": "B(q)/F(q) with theta=[b1,b2,f1]",
            "theta": theta_identifiable.tolist(),
        },
        "common_factor_structure": {
            "type": "OE",
            "parameterization": "B(q)/F(q) with theta=[b1,b2,f1,f2]",
            "theta": theta_common.tolist(),
            "factor": "1+0.25 q^(-1)",
            "base_theta": theta_base.tolist(),
        },
        "parameters": {
            "n_frequency_points": int(len(omega)),
            "finite_difference_step": 1e-6,
        },
        "files": {"data": "data.npz", "generator": "generate_data.py"},
    }
    save_json(output_dir / "metadata.json", metadata)
    return metadata


def main() -> int:
    import argparse

    parser = argparse.ArgumentParser(
        description="Generate the Chapter 4 identifiability dataset."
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
