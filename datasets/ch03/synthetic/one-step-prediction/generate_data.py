#!/usr/bin/env python3
"""Generate data for Ljung's one-step predictor."""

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

from common import (  # noqa: E402
    generate_scalar_record,
    make_config,
    one_step_predictor,
    save_json,
)


def generate_dataset(
    output_dir: Path,
    parameters: dict[str, float | int] | None = None,
) -> dict[str, object]:
    """Generate the model record and its reference one-step prediction."""

    output_dir.mkdir(parents=True, exist_ok=True)
    config = make_config(parameters)
    record = generate_scalar_record(config)
    clean = np.asarray(record["y_clean"], dtype=float)
    measured = np.asarray(record["y"], dtype=float)
    noise_pole = float(record["h_pole"])
    prediction = one_step_predictor(clean, measured, noise_pole)
    error = measured - prediction

    np.savez_compressed(
        output_dir / "data.npz",
        **record,
        y_hat_one_step=prediction,
        prediction_error_one_step=error,
    )

    metadata: dict[str, object] = {
        "experiment": "Chapter 3 Simulation 03: one-step prediction",
        "equations": "(3.12)--(3.25)",
        "predictor": (
            "y_hat(t|t-1) = H^(-1)(q)G(q)u(t) "
            "+ [1-H^(-1)(q)]y(t)"
        ),
        "innovation_identity": (
            "y(t) - y_hat(t|t-1) = e(t)"
        ),
        "model": {
            "G(q)": "0.8 q^(-1) / (1 - 0.6 q^(-1))",
            "H(q)": "1 / (1 - 0.7 q^(-1))",
        },
        "parameters": {key: float(value) if isinstance(value, float) else int(value) for key, value in config.items()},
        "files": {"data": "data.npz", "generator": "generate_data.py"},
    }
    save_json(output_dir / "metadata.json", metadata)
    return metadata


def main() -> int:
    import argparse

    parser = argparse.ArgumentParser(
        description="Generate the Chapter 3 one-step-prediction dataset."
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
