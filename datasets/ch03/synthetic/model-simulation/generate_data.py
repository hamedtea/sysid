#!/usr/bin/env python3
"""Generate the reusable dataset for Chapter 3, Simulation 01."""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np


COMMON_DIR = (
    Path(__file__).resolve().parents[4]
    / "chapters"
    / "03-simulation-prediction-control"
    / "simulations"
)
sys.path.insert(0, str(COMMON_DIR))

from common import generate_scalar_record, make_config, save_json  # noqa: E402


def generate_dataset(
    output_dir: Path,
    parameters: dict[str, float | int] | None = None,
) -> dict[str, object]:
    """Generate u, e, y_clean, v, and y for equations (3.1)--(3.3)."""

    output_dir.mkdir(parents=True, exist_ok=True)
    config = make_config(parameters)
    record = generate_scalar_record(config)
    np.savez_compressed(output_dir / "data.npz", **record)

    metadata: dict[str, object] = {
        "experiment": "Chapter 3 Simulation 01: model simulation",
        "equations": "(3.1)--(3.3)",
        "model": {
            "G(q)": "0.8 q^(-1) / (1 - 0.6 q^(-1))",
            "H(q)": "1 / (1 - 0.7 q^(-1))",
            "description": "y(t) = G(q)u(t) + H(q)e(t)",
        },
        "signals": {
            "u": "known broadband input",
            "e": "Gaussian innovation",
            "y_clean": "G(q)u(t)",
            "v": "H(q)e(t)",
            "y": "y_clean(t) + v(t)",
        },
        "parameters": {key: float(value) if isinstance(value, float) else int(value) for key, value in config.items()},
        "files": {"data": "data.npz", "generator": "generate_data.py"},
    }
    save_json(output_dir / "metadata.json", metadata)
    return metadata


def main() -> int:
    import argparse

    parser = argparse.ArgumentParser(
        description="Generate the Chapter 3 model-simulation dataset."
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
