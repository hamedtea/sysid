#!/usr/bin/env python3
"""Simulation 01: impulse response and zero-order-hold sampling.

The experiment verifies the connection between equations (2.1)--(2.6) in
Ljung (1999):

1. define a causal continuous-time impulse response;
2. integrate it over sampling intervals;
3. apply a zero-order-hold input;
4. compare the sampled convolution with the discrete-time convolution.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def continuous_impulse_response(
    time: np.ndarray, gain: float, time_constant: float
) -> np.ndarray:
    """Return g(t) = gain/time_constant * exp(-t/time_constant)."""

    return (gain / time_constant) * np.exp(-time / time_constant)


def sampled_impulse_response(
    sample_period: float,
    n_samples: int,
    gain: float,
    time_constant: float,
) -> np.ndarray:
    """Integrate the continuous impulse response over each sample interval."""

    ell = np.arange(1, n_samples + 1, dtype=float)
    return gain * (
        np.exp(-(ell - 1.0) * sample_period / time_constant)
        - np.exp(-ell * sample_period / time_constant)
    )


def sampled_convolution_sum(
    input_sequence: np.ndarray, sampled_response: np.ndarray
) -> np.ndarray:
    """Evaluate y[k] = sum_l g_T[l] u[k-l] with the one-sample delay."""

    output = np.zeros_like(input_sequence, dtype=float)
    n_samples = len(input_sequence)
    for k in range(1, n_samples):
        largest_lag = min(k, len(sampled_response))
        for ell in range(1, largest_lag + 1):
            output[k] += (
                sampled_response[ell - 1] * input_sequence[k - ell]
            )
    return output


def sampled_convolution_vectorized(
    input_sequence: np.ndarray, sampled_response: np.ndarray
) -> np.ndarray:
    """Evaluate the same delayed convolution with NumPy."""

    convolution = np.convolve(input_sequence, sampled_response)
    output = np.zeros_like(input_sequence, dtype=float)
    output[1:] = convolution[: len(input_sequence) - 1]
    return output


def zoh_pulse_output(
    time: np.ndarray,
    sample_period: float,
    gain: float,
    time_constant: float,
) -> np.ndarray:
    """Continuous output for u(t)=1 on [0,T) and zero afterwards."""

    area = lambda x: gain * (1.0 - np.exp(-x / time_constant))
    upper = np.maximum(time, 0.0)
    lower = np.maximum(time - sample_period, 0.0)
    return area(upper) - area(lower)


def run_experiment(output_dir: Path, show: bool = False) -> dict[str, object]:
    output_dir.mkdir(parents=True, exist_ok=True)
    figure_dir = output_dir / "figures"
    figure_dir.mkdir(parents=True, exist_ok=True)

    gain = 1.5
    time_constant = 2.0
    sample_period = 0.5
    n_samples = 40
    discrete_pole = np.exp(-sample_period / time_constant)

    sample_index = np.arange(n_samples)
    sample_time = sample_index * sample_period
    interval_index = np.arange(1, n_samples + 1)

    continuous_time = np.linspace(
        0.0, n_samples * sample_period, 4000
    )
    continuous_response = continuous_impulse_response(
        continuous_time, gain, time_constant
    )
    sampled_response = sampled_impulse_response(
        sample_period, n_samples, gain, time_constant
    )

    impulse_input = np.zeros(n_samples)
    impulse_input[0] = 1.0
    impulse_output_sum = sampled_convolution_sum(
        impulse_input, sampled_response
    )
    impulse_output_vectorized = sampled_convolution_vectorized(
        impulse_input, sampled_response
    )
    continuous_pulse_output = zoh_pulse_output(
        sample_time, sample_period, gain, time_constant
    )

    test_input = np.zeros(n_samples)
    test_input[0:6] = 1.0
    test_input[6:14] = -0.5
    test_input[14:24] = 0.75
    test_input[24:] = 0.25
    test_output_sum = sampled_convolution_sum(
        test_input, sampled_response
    )
    test_output_vectorized = sampled_convolution_vectorized(
        test_input, sampled_response
    )

    continuous_pulse_input = (
        (continuous_time >= 0.0) & (continuous_time < sample_period)
    ).astype(float)
    impulse_error = np.max(
        np.abs(impulse_output_sum - continuous_pulse_output)
    )
    convolution_error = np.max(
        np.abs(test_output_sum - test_output_vectorized)
    )
    response_tail = gain - np.sum(sampled_response)

    figure, axes = plt.subplots(
        2, 2, figsize=(12, 8), constrained_layout=True
    )

    axes[0, 0].plot(
        continuous_time,
        continuous_response,
        label=r"continuous $g(\tau)$",
        color="tab:blue",
    )
    axes[0, 0].bar(
        interval_index * sample_period,
        sampled_response,
        width=0.8 * sample_period,
        alpha=0.45,
        label=r"sampled $g_T(\ell)$",
        color="tab:orange",
    )
    axes[0, 0].set_title("Continuous and sampled impulse response")
    axes[0, 0].set_xlabel("time")
    axes[0, 0].set_ylabel("response")
    axes[0, 0].legend()
    axes[0, 0].grid(alpha=0.25)

    axes[0, 1].step(
        continuous_time,
        continuous_pulse_input,
        where="post",
        color="tab:orange",
        label=r"ZOH input $u(t)$",
    )
    output_axis = axes[0, 1].twinx()
    output_axis.plot(
        continuous_time,
        zoh_pulse_output(
            continuous_time, sample_period, gain, time_constant
        ),
        color="tab:blue",
        label=r"continuous output $y(t)$",
    )
    output_axis.scatter(
        sample_time[1:],
        impulse_output_sum[1:],
        color="black",
        s=15,
        label=r"sampled $y(kT)$",
        zorder=3,
    )
    axes[0, 1].set_title("Zero-order-hold pulse experiment")
    axes[0, 1].set_xlabel("time")
    axes[0, 1].set_ylabel("input", color="tab:orange")
    output_axis.set_ylabel("output", color="tab:blue")
    axes[0, 1].grid(alpha=0.25)
    left_handles, left_labels = axes[0, 1].get_legend_handles_labels()
    right_handles, right_labels = output_axis.get_legend_handles_labels()
    axes[0, 1].legend(
        left_handles + right_handles,
        left_labels + right_labels,
        loc="upper right",
        fontsize=8,
    )

    axes[1, 0].step(
        sample_time,
        test_input,
        where="post",
        label=r"input $u_k$",
        color="tab:orange",
    )
    axes[1, 0].plot(
        sample_time,
        test_output_sum,
        "o-",
        ms=3,
        label=r"sum in (2.6)",
        color="tab:blue",
    )
    axes[1, 0].set_title("General piecewise-constant input")
    axes[1, 0].set_xlabel("sample time")
    axes[1, 0].set_ylabel("amplitude")
    axes[1, 0].legend()
    axes[1, 0].grid(alpha=0.25)

    absolute_error = np.maximum(
        np.abs(test_output_sum - test_output_vectorized), 1e-18
    )
    axes[1, 1].stem(
        sample_time,
        absolute_error,
        linefmt="tab:red",
        markerfmt=".",
        basefmt=" ",
    )
    axes[1, 1].set_yscale("log")
    axes[1, 1].set_title("Implementation error")
    axes[1, 1].set_xlabel("sample time")
    axes[1, 1].set_ylabel("absolute error")
    axes[1, 1].grid(alpha=0.25, which="both")

    figure_path = figure_dir / "impulse-response-sampling.png"
    figure.savefig(figure_path, dpi=160)
    if show:
        plt.show()
    plt.close(figure)

    data_path = output_dir / "data.npz"
    np.savez_compressed(
        data_path,
        continuous_time=continuous_time,
        continuous_response=continuous_response,
        interval_index=interval_index,
        sampled_response=sampled_response,
        sample_time=sample_time,
        impulse_input=impulse_input,
        impulse_output=impulse_output_sum,
        test_input=test_input,
        test_output=test_output_sum,
        continuous_pulse_input=continuous_pulse_input,
        continuous_pulse_output=zoh_pulse_output(
            continuous_time, sample_period, gain, time_constant
        ),
        gain=gain,
        time_constant=time_constant,
        sample_period=sample_period,
    )

    results: dict[str, object] = {
        "parameters": {
            "gain": gain,
            "time_constant": time_constant,
            "sample_period": sample_period,
            "n_samples": n_samples,
        },
        "continuous_impulse_response": (
            "g(tau) = gain/time_constant * exp(-tau/time_constant)"
        ),
        "sampled_impulse_response": (
            "g_T(ell) = gain * "
            "[exp(-(ell-1)T/time_constant) - exp(-ell T/time_constant)]"
        ),
        "discrete_pole": float(discrete_pole),
        "discrete_transfer_function": (
            "G_T(q) = gain*(1-a) q^(-1)/(1-a q^(-1)), "
            "a=exp(-T/time_constant)"
        ),
        "finite_response_sum": float(np.sum(sampled_response)),
        "max_impulse_sampling_error": float(impulse_error),
        "max_convolution_implementation_error": float(convolution_error),
        "unrepresented_impulse_response_tail": float(response_tail),
        "first_five_sampled_coefficients": sampled_response[:5].tolist(),
        "artifacts": {
            "figure": str(figure_path.relative_to(output_dir)),
            "data": str(data_path.relative_to(output_dir)),
        },
    }
    results_path = output_dir / "results.json"
    results_path.write_text(
        json.dumps(results, indent=2) + "\n", encoding="utf-8"
    )

    print(json.dumps(results, indent=2))
    return results


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Run Chapter 2 Simulation 01."
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path(__file__).resolve().parent,
        help="directory for figures, data, and results",
    )
    parser.add_argument(
        "--show",
        action="store_true",
        help="show the figure after saving it",
    )
    args = parser.parse_args()
    run_experiment(args.output_dir, show=args.show)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
