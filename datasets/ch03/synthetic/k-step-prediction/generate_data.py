#!/usr/bin/env python3
"""Generate data for the Chapter 3 k-step prediction experiment."""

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
    k_step_predictor,
    make_config,
    save_json,
)


HORIZONS = np.array([1, 2, 5, 10], dtype=int)


def generate_dataset(
    output_dir: Path,
    parameters: dict[str, float | int] | None = None,
) -> dict[str, object]:
    """Generate k-step predictions and future-innovation errors."""

    output_dir.mkdir(parents=True, exist_ok=True)
    config = make_config(parameters)
    record = generate_scalar_record(config)
    clean = np.asarray(record["y_clean"], dtype=float)
    disturbance = np.asarray(record["v"], dtype=float)
    measured = np.asarray(record["y"], dtype=float)
    noise_pole = float(record["h_pole"])

    arrays: dict[str, np.ndarray | float | int] = dict(record)
    for horizon in HORIZONS:
        prediction = k_step_predictor(
            clean, disturbance, noise_pole, int(horizon)
        )
        actual = measured[int(horizon) :]
        arrays[f"y_target_h{horizon}"] = actual
        arrays[f"y_hat_h{horizon}"] = prediction
        arrays[f"prediction_error_h{horizon}"] = actual - prediction
        arrays[f"future_innovation_error_h{horizon}"] = (
            disturbance[int(horizon) :]
            - noise_pole**int(horizon) * disturbance[:-int(horizon)]
        )
    arrays["prediction_horizons"] = HORIZONS
    np.savez_compressed(output_dir / "data.npz", **arrays)

    metadata: dict[str, object] = {
        "experiment": "Chapter 3 Simulation 04: k-step prediction",
        "equations": "(3.26)--(3.34)",
        "horizons": HORIZONS.tolist(),
        "predictor": (
            "y_hat(t|t-k) = W_k(q)G(q)u(t) "
            "+ [1-W_k(q)]y(t)"
        ),
        "noise_model": "H(q) = 1 / (1 - 0.7 q^(-1))",
        "theoretical_error_variance": (
            "lambda * sum_{j=0}^{k-1} h_pole^(2j)"
        ),
        "parameters": {key: float(value) if isinstance(value, float) else int(value) for key, value in config.items()},
        "files": {"data": "data.npz", "generator": "generate_data.py"},
    }
    save_json(output_dir / "metadata.json", metadata)
    return metadata


def main() -> int:
    import argparse

    parser = argparse.ArgumentParser(
        description="Generate the Chapter 3 k-step-prediction dataset."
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
