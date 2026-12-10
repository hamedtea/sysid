#!/usr/bin/env python3
"""Generate data for Theorem 2.1 and finite-record filtering."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np


DEFAULT_PARAMETERS = {
    "n_samples": 1024,
    "history": 2000,
    "sample_period": 1.0,
    "system_gain": 0.8,
    "system_pole": 0.6,
    "cosine_amplitude": 0.6,
    "sine_amplitude": 0.4,
    "cosine_bin": 7,
    "sine_bin": 13,
    "input_bound": 1.0,
}


def generate_dataset(
    output_dir: Path,
    parameters: dict[str, float | int] | None = None,
) -> dict[str, object]:
    """Generate an input with prehistory and two finite-record outputs."""

    config = dict(DEFAULT_PARAMETERS)
    if parameters is not None:
        config.update(parameters)
    output_dir.mkdir(parents=True, exist_ok=True)

    n_samples = int(config["n_samples"])
    history = int(config["history"])
    sample_period = float(config["sample_period"])
    system_gain = float(config["system_gain"])
    system_pole = float(config["system_pole"])
    cosine_amplitude = float(config["cosine_amplitude"])
    sine_amplitude = float(config["sine_amplitude"])
    cosine_bin = int(config["cosine_bin"])
    sine_bin = int(config["sine_bin"])
    input_bound = float(config["input_bound"])

    k_all = np.arange(-history, n_samples + 1, dtype=int)
    w_all = (
        cosine_amplitude
        * np.cos(2.0 * np.pi * cosine_bin * k_all / n_samples)
        + sine_amplitude
        * np.sin(2.0 * np.pi * sine_bin * k_all / n_samples)
    )
    s_all = np.zeros_like(w_all, dtype=float)
    for index in range(1, len(w_all)):
        s_all[index] = (
            system_pole * s_all[index - 1]
            + system_gain * w_all[index - 1]
        )

    record_start = int(np.flatnonzero(k_all == 1)[0])
    k = np.arange(1, n_samples + 1, dtype=int)
    w = w_all[record_start : record_start + n_samples]
    true_output = s_all[record_start : record_start + n_samples]

    finite_output = np.zeros(n_samples, dtype=float)
    for index in range(1, n_samples):
        finite_output[index] = (
            system_pole * finite_output[index - 1]
            + system_gain * w[index - 1]
        )

    np.savez_compressed(
        output_dir / "data.npz",
        k=k,
        t=sample_period * k,
        w=w,
        s_true=true_output,
        s_finite=finite_output,
        n_samples=n_samples,
        history=history,
        sample_period=sample_period,
        system_gain=system_gain,
        system_pole=system_pole,
        input_bound=input_bound,
    )

    c_g = system_gain / (1.0 - system_pole) ** 2
    remainder_bound = 2.0 * input_bound * c_g / np.sqrt(n_samples)
    metadata: dict[str, object] = {
        "experiment": "Chapter 2 Simulation 06: finite-record filtering",
        "theorem": "Theorem 2.1, equations (2.50)--(2.56)",
        "system": {
            "transfer_function": (
                "G(q) = 0.8 q^(-1) / (1 - 0.6 q^(-1))"
            ),
            "gain": system_gain,
            "pole": system_pole,
            "C_G_sum_k_abs_g_k": c_g,
        },
        "input": {
            "bound_used_in_theorem": input_bound,
            "cosine_amplitude": cosine_amplitude,
            "sine_amplitude": sine_amplitude,
            "cosine_bin": cosine_bin,
            "sine_bin": sine_bin,
        },
        "record": {
            "n_samples": n_samples,
            "history": history,
            "sample_period": sample_period,
            "remainder_bound": remainder_bound,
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
        description="Generate the finite-record filtering dataset."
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
