#!/usr/bin/env python3
"""Generate the deterministic finite record for Simulation 03."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np


DEFAULT_PARAMETERS = {
    "n_samples": 256,
    "sample_period": 1.0,
    "cosine_bin": 17,
    "sine_bin": 61,
    "third_bin": 89,
    "cosine_amplitude": 1.0,
    "sine_amplitude": 0.6,
    "third_amplitude": 0.3,
    "third_phase": 0.2,
}


def generate_dataset(
    output_dir: Path,
    parameters: dict[str, float | int] | None = None,
) -> dict[str, object]:
    """Generate a finite DFT-grid record and save its metadata."""

    config = dict(DEFAULT_PARAMETERS)
    if parameters is not None:
        config.update(parameters)

    output_dir.mkdir(parents=True, exist_ok=True)

    n_samples = int(config["n_samples"])
    sample_period = float(config["sample_period"])
    cosine_bin = int(config["cosine_bin"])
    sine_bin = int(config["sine_bin"])
    third_bin = int(config["third_bin"])
    cosine_amplitude = float(config["cosine_amplitude"])
    sine_amplitude = float(config["sine_amplitude"])
    third_amplitude = float(config["third_amplitude"])
    third_phase = float(config["third_phase"])

    k = np.arange(n_samples, dtype=int)
    time = sample_period * k
    cosine = cosine_amplitude * np.cos(
        2.0 * np.pi * cosine_bin * k / n_samples
    )
    sine = sine_amplitude * np.sin(
        2.0 * np.pi * sine_bin * k / n_samples
    )
    third_component = third_amplitude * np.cos(
        2.0 * np.pi * third_bin * k / n_samples + third_phase
    )
    signal = cosine + sine + third_component

    data_path = output_dir / "data.npz"
    np.savez_compressed(
        data_path,
        k=k,
        t=time,
        u=signal,
        cosine_component=cosine,
        sine_component=sine,
        third_component=third_component,
        n_samples=n_samples,
        sample_period=sample_period,
        cosine_bin=cosine_bin,
        sine_bin=sine_bin,
        third_bin=third_bin,
    )

    metadata: dict[str, object] = {
        "experiment": "Chapter 2 Simulation 03: DFT and Parseval",
        "equations": "(2.37)--(2.44)",
        "deterministic": True,
        "record": {
            "n_samples": n_samples,
            "sample_period": sample_period,
            "signal": (
                "cosine + sine + phase-shifted cosine on DFT-grid bins"
            ),
        },
        "components": [
            {
                "kind": "cosine",
                "bin": cosine_bin,
                "amplitude": cosine_amplitude,
                "phase": 0.0,
            },
            {
                "kind": "sine",
                "bin": sine_bin,
                "amplitude": sine_amplitude,
                "phase": 0.0,
            },
            {
                "kind": "cosine",
                "bin": third_bin,
                "amplitude": third_amplitude,
                "phase": third_phase,
            },
        ],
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
        description="Generate the Chapter 2 DFT and Parseval dataset."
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
