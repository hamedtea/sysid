#!/usr/bin/env python3
"""Generate deterministic records for the periodogram experiment."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np


DEFAULT_PARAMETERS = {
    "n_samples": 512,
    "sample_period": 1.0,
    "sinusoid_bin": 20,
    "sinusoid_amplitude": 1.2,
    "sinusoid_phase": 0.15,
    "period": 16,
}


def generate_dataset(
    output_dir: Path,
    parameters: dict[str, float | int] | None = None,
) -> dict[str, object]:
    """Generate a DFT-grid sinusoid and a finite periodic record."""

    config = dict(DEFAULT_PARAMETERS)
    if parameters is not None:
        config.update(parameters)

    output_dir.mkdir(parents=True, exist_ok=True)

    n_samples = int(config["n_samples"])
    sample_period = float(config["sample_period"])
    sinusoid_bin = int(config["sinusoid_bin"])
    sinusoid_amplitude = float(config["sinusoid_amplitude"])
    sinusoid_phase = float(config["sinusoid_phase"])
    period = int(config["period"])

    if n_samples % period != 0:
        raise ValueError("n_samples must be a multiple of period")

    k = np.arange(n_samples, dtype=int)
    time = sample_period * k
    sinusoid = sinusoid_amplitude * np.cos(
        2.0 * np.pi * sinusoid_bin * k / n_samples
        + sinusoid_phase
    )
    pattern = np.array(
        [
            0.0,
            1.0,
            0.5,
            -0.5,
            -1.0,
            -0.5,
            0.5,
            1.0,
            0.0,
            -1.0,
            -0.5,
            0.5,
            1.0,
            0.5,
            -0.5,
            -1.0,
        ],
        dtype=float,
    )
    if len(pattern) != period:
        raise ValueError("the periodic pattern length must equal period")
    periodic_signal = np.tile(pattern, n_samples // period)

    np.savez_compressed(
        output_dir / "data.npz",
        k=k,
        t=time,
        sinusoid=sinusoid,
        periodic_signal=periodic_signal,
        periodic_pattern=pattern,
        n_samples=n_samples,
        sample_period=sample_period,
        sinusoid_bin=sinusoid_bin,
        sinusoid_amplitude=sinusoid_amplitude,
        sinusoid_phase=sinusoid_phase,
        period=period,
    )

    metadata: dict[str, object] = {
        "experiment": "Chapter 2 Simulation 04: periodogram",
        "equations": "(2.43), (2.46), and (2.49)",
        "deterministic": True,
        "record": {
            "n_samples": n_samples,
            "sample_period": sample_period,
            "periodic_period": period,
        },
        "sinusoid": {
            "bin": sinusoid_bin,
            "amplitude": sinusoid_amplitude,
            "phase": sinusoid_phase,
        },
        "files": {
            "data": "data.npz",
            "generator": "generate_data.py",
        },
    }
    (output_dir / "metadata.json").write_text(
        json.dumps(metadata, indent=2) + "\n", encoding="utf-8"
    )
    return metadata


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Generate the Chapter 2 periodogram dataset."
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
