#!/usr/bin/env python3
"""Generate data for convolution, recursive, and W(q) observers."""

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
    convolution_observer,
    generate_scalar_record,
    make_config,
    observer_family_prediction,
    recursive_observer,
    save_json,
)


RHO_VALUES = np.array([0.0, 0.4, 0.7, 0.9], dtype=float)


def generate_dataset(
    output_dir: Path,
    parameters: dict[str, float | int] | None = None,
) -> dict[str, object]:
    """Generate observer estimates for the deterministic model (3.35)."""

    output_dir.mkdir(parents=True, exist_ok=True)
    config = make_config(parameters)
    record = generate_scalar_record(config)
    input_signal = np.asarray(record["u"], dtype=float)
    clean = np.asarray(record["y_clean"], dtype=float)
    measured = np.asarray(record["y"], dtype=float)
    gain = float(record["g_gain"])
    pole = float(record["g_pole"])

    convolution = convolution_observer(input_signal, gain, pole)
    recursive = recursive_observer(
        input_signal, measured, gain, pole
    )
    family = np.vstack(
        [observer_family_prediction(clean, measured, rho) for rho in RHO_VALUES]
    )

    np.savez_compressed(
        output_dir / "data.npz",
        **record,
        y_measured=measured,
        y_convolution=convolution,
        y_recursive=recursive,
        rho_values=RHO_VALUES,
        y_w_family=family,
    )

    metadata: dict[str, object] = {
        "experiment": "Chapter 3 Simulation 05: observer family",
        "equations": "(3.35)--(3.45)",
        "deterministic_model": "y^D(t) = G(q)u(t)",
        "convolution_observer": (
            "y_hat(t|t-1) = sum_{j>=1} g(j)u(t-j)"
        ),
        "recursive_observer": (
            "y_hat(t|t-1) = 0.6 y(t-1) + 0.8 u(t-1)"
        ),
        "W_family": "W(q) = 1 - rho q^(-1)",
        "rho_values": RHO_VALUES.tolist(),
        "spectrum_relation": (
            "Phi_epsilon(omega) = |W(exp(i omega))|^2 Phi_v(omega)"
        ),
        "parameters": {key: float(value) if isinstance(value, float) else int(value) for key, value in config.items()},
        "files": {"data": "data.npz", "generator": "generate_data.py"},
    }
    save_json(output_dir / "metadata.json", metadata)
    return metadata


def main() -> int:
    import argparse

    parser = argparse.ArgumentParser(
        description="Generate the Chapter 3 observer-family dataset."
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
