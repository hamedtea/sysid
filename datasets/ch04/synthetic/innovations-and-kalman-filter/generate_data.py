#!/usr/bin/env python3
"""Generate data for Chapter 4 Simulation 03."""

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

from common import generate_input, save_json  # noqa: E402


def generate_dataset(output_dir: Path) -> dict[str, object]:
    """Generate a state-space record with process and measurement noise."""

    output_dir.mkdir(parents=True, exist_ok=True)
    n_samples = 1800
    seed = 4303
    rng = np.random.default_rng(seed)
    k = np.arange(n_samples, dtype=int)
    input_signal = generate_input(k, rng)

    A = np.array([[0.80, 0.10], [0.00, 0.65]])
    B = np.array([[0.45], [0.20]])
    C = np.array([[1.0, 0.30]])
    Q = np.diag([0.08, 0.03])
    R = np.array([[0.20]])
    R12 = np.zeros((2, 1))

    process_noise = rng.multivariate_normal(
        mean=np.zeros(2), cov=Q, size=n_samples
    )
    measurement_noise = np.sqrt(R[0, 0]) * rng.standard_normal(n_samples)
    states = np.zeros((n_samples, 2))
    outputs = np.zeros(n_samples)
    for index in range(n_samples):
        outputs[index] = (
            (C @ states[index])[0] + measurement_noise[index]
        )
        if index + 1 < n_samples:
            states[index + 1] = (
                A @ states[index]
                + B[:, 0] * input_signal[index]
                + process_noise[index]
            )

    np.savez_compressed(
        output_dir / "data.npz",
        k=k,
        t=k.astype(float),
        u=input_signal,
        x=states,
        y=outputs,
        w=process_noise,
        v=measurement_noise,
        A=A,
        B=B,
        C=C,
        Q=Q,
        R=R,
        R12=R12,
        n_samples=n_samples,
        seed=seed,
    )
    metadata: dict[str, object] = {
        "experiment": "Chapter 4 Simulation 03: innovations and Kalman filter",
        "equations": "(4.81)--(4.96)",
        "model": {
            "state_equation": "x(t+1)=A x(t)+B u(t)+w(t)",
            "measurement_equation": "y(t)=C x(t)+v(t)",
            "A": A.tolist(),
            "B": B.tolist(),
            "C": C.tolist(),
        },
        "noise_covariances": {
            "Q": Q.tolist(),
            "R": R.tolist(),
            "R12": R12.tolist(),
        },
        "parameters": {
            "n_samples": n_samples,
            "seed": seed,
        },
        "files": {"data": "data.npz", "generator": "generate_data.py"},
    }
    save_json(output_dir / "metadata.json", metadata)
    return metadata


def main() -> int:
    import argparse

    parser = argparse.ArgumentParser(
        description="Generate the Chapter 4 Kalman-filter dataset."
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
