"""Compare 32-delay-tap LOS and NLOS fixed UWB channels."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


NUM_TAPS = 32
CHIP_RATE_HZ = 499.2e6
LOS_SEED = 2025
FFT_LENGTH = 8192


def build_32_tap_channel(
    sample_rate_hz: float,
    chip_rate_hz: float = CHIP_RATE_HZ,
    los: bool = True,
    seed: int = LOS_SEED,
) -> tuple[np.ndarray, np.ndarray, np.ndarray, int]:
    """Build a reproducible 32-bin tapped-delay-line channel.

    One delay bin is spaced by one UWB chip period.  The LOS channel has an
    active tap at index zero.  The NLOS channel has no energy in the first
    four delay bins; its first active path is the reflected path at index four.
    """

    samples_per_chip = int(round(sample_rate_hz / chip_rate_hz))
    if samples_per_chip <= 0:
        raise ValueError("sample rate must be greater than the chip rate")

    tap_indices = np.arange(NUM_TAPS, dtype=int)
    delay_samples = tap_indices * samples_per_chip
    rng = np.random.default_rng(seed)

    phases = rng.uniform(-np.pi, np.pi, size=NUM_TAPS)
    amplitudes = np.exp(-tap_indices / 11.0)
    amplitudes *= 0.85 + 0.30 * rng.random(NUM_TAPS)

    if los:
        amplitudes[0] = 1.0
        phases[0] = 0.0
    else:
        amplitudes[:4] = 0.0
        amplitudes[4] = 0.90
        phases[4] = 0.0

    coefficients = amplitudes * np.exp(1j * phases)
    impulse_response = np.zeros(delay_samples[-1] + 1, dtype=complex)
    np.add.at(impulse_response, delay_samples, coefficients)
    return impulse_response, tap_indices, delay_samples, coefficients


def centered_frequency_response(
    impulse_response: np.ndarray,
    sample_rate_hz: float,
    fft_length: int = FFT_LENGTH,
) -> tuple[np.ndarray, np.ndarray]:
    """Return the centered frequency axis and channel response."""

    frequency_hz = np.fft.fftshift(
        np.fft.fftfreq(fft_length, d=1.0 / sample_rate_hz)
    )
    response = np.fft.fftshift(np.fft.fft(impulse_response, n=fft_length))
    return frequency_hz, response


def make_figure(
    input_signal: np.ndarray,
    received_los: np.ndarray,
    received_nlos: np.ndarray,
    input_time_s: np.ndarray,
    received_time_s: np.ndarray,
    tap_indices: np.ndarray,
    delay_ns: np.ndarray,
    coefficients_los: np.ndarray,
    coefficients_nlos: np.ndarray,
    frequency_hz: np.ndarray,
    response_los: np.ndarray,
    response_nlos: np.ndarray,
    output_path: Path,
) -> None:
    """Save the LOS/NLOS comparison figure."""

    figure, axes = plt.subplots(3, 2, figsize=(13, 11), constrained_layout=True)

    axes[0, 0].stem(
        tap_indices,
        np.abs(coefficients_los),
        linefmt="C0-",
        markerfmt="C0o",
        basefmt="k-",
    )
    axes[0, 0].set_title("LOS channel: 32 delay bins")
    axes[0, 0].set_xlabel("Delay-tap index")
    axes[0, 0].set_ylabel("Path magnitude")
    axes[0, 0].axvline(0, color="C3", linestyle="--", alpha=0.7, label="LOS tap")
    axes[0, 0].legend(loc="upper right")
    axes[0, 0].grid(True, alpha=0.3)

    axes[0, 1].stem(
        tap_indices,
        np.abs(coefficients_nlos),
        linefmt="C1-",
        markerfmt="C1o",
        basefmt="k-",
    )
    axes[0, 1].set_title("NLOS channel: 32 delay bins")
    axes[0, 1].set_xlabel("Delay-tap index")
    axes[0, 1].set_ylabel("Path magnitude")
    axes[0, 1].axvline(
        4, color="C3", linestyle="--", alpha=0.7, label="first reflected tap"
    )
    axes[0, 1].legend(loc="upper right")
    axes[0, 1].grid(True, alpha=0.3)

    axes[1, 0].plot(
        received_time_s * 1e9,
        np.abs(received_los),
        color="C0",
        linewidth=0.9,
    )
    axes[1, 0].set_title("Anchor output: LOS channel")
    axes[1, 0].set_xlabel("Fast time [ns]")
    axes[1, 0].set_ylabel(r"$|r_{\mathrm{LOS}}[n]|$")
    axes[1, 0].grid(True, alpha=0.3)

    axes[1, 1].plot(
        received_time_s * 1e9,
        np.abs(received_nlos),
        color="C1",
        linewidth=0.9,
    )
    axes[1, 1].set_title("Anchor output: NLOS channel")
    axes[1, 1].set_xlabel("Fast time [ns]")
    axes[1, 1].set_ylabel(r"$|r_{\mathrm{NLOS}}[n]|$")
    axes[1, 1].grid(True, alpha=0.3)

    magnitude_los_db = 20.0 * np.log10(np.maximum(np.abs(response_los), 1e-12))
    magnitude_nlos_db = 20.0 * np.log10(np.maximum(np.abs(response_nlos), 1e-12))
    frequency_ghz = frequency_hz / 1e9

    axes[2, 0].plot(frequency_ghz, magnitude_los_db, color="C0")
    axes[2, 0].set_title("LOS channel frequency response")
    axes[2, 0].set_xlabel("Baseband frequency [GHz]")
    axes[2, 0].set_ylabel("$20\\log_{10}|H(f)|$ [dB]")
    axes[2, 0].set_xlim(-4.0, 4.0)
    axes[2, 0].grid(True, alpha=0.3)

    axes[2, 1].plot(frequency_ghz, magnitude_nlos_db, color="C1")
    axes[2, 1].set_title("NLOS channel frequency response")
    axes[2, 1].set_xlabel("Baseband frequency [GHz]")
    axes[2, 1].set_ylabel("$20\\log_{10}|H(f)|$ [dB]")
    axes[2, 1].set_xlim(-4.0, 4.0)
    axes[2, 1].grid(True, alpha=0.3)

    figure.suptitle(
        "Chapter 5 — 32-tap fixed UWB channel: LOS versus NLOS", fontsize=15
    )
    figure.savefig(output_path, dpi=180)
    plt.close(figure)


def make_first_arrival_figure(
    received_los: np.ndarray,
    received_nlos: np.ndarray,
    received_time_s: np.ndarray,
    delay_ns: np.ndarray,
    coefficients_los: np.ndarray,
    coefficients_nlos: np.ndarray,
    focus_window_ns: float,
    output_path: Path,
) -> None:
    """Save a zoomed view of the first LOS and NLOS arrivals."""

    if focus_window_ns <= 0.0:
        raise ValueError("focus window must be positive")

    tap_mask = delay_ns <= focus_window_ns
    time_mask = received_time_s * 1e9 <= focus_window_ns
    first_los_ns = float(delay_ns[np.flatnonzero(np.abs(coefficients_los) > 0)[0]])
    first_nlos_ns = float(delay_ns[np.flatnonzero(np.abs(coefficients_nlos) > 0)[0]])

    figure, axes = plt.subplots(2, 2, figsize=(12, 8), constrained_layout=True)

    axes[0, 0].stem(
        delay_ns[tap_mask],
        np.abs(coefficients_los[tap_mask]),
        linefmt="C0-",
        markerfmt="C0o",
        basefmt="k-",
    )
    axes[0, 0].axvline(
        first_los_ns, color="C3", linestyle="--", label="first path"
    )
    axes[0, 0].set_title("LOS channel — focused impulse response")
    axes[0, 0].set_xlabel("Delay [ns]")
    axes[0, 0].set_ylabel("Path magnitude")
    axes[0, 0].set_xlim(0.0, focus_window_ns)
    axes[0, 0].legend(loc="upper right")
    axes[0, 0].grid(True, alpha=0.3)

    axes[0, 1].stem(
        delay_ns[tap_mask],
        np.abs(coefficients_nlos[tap_mask]),
        linefmt="C1-",
        markerfmt="C1o",
        basefmt="k-",
    )
    axes[0, 1].axvline(
        first_nlos_ns, color="C3", linestyle="--", label="first path"
    )
    axes[0, 1].set_title("NLOS channel — focused impulse response")
    axes[0, 1].set_xlabel("Delay [ns]")
    axes[0, 1].set_ylabel("Path magnitude")
    axes[0, 1].set_xlim(0.0, focus_window_ns)
    axes[0, 1].legend(loc="upper right")
    axes[0, 1].grid(True, alpha=0.3)

    axes[1, 0].plot(
        received_time_s[time_mask] * 1e9,
        np.abs(received_los[time_mask]),
        color="C0",
    )
    axes[1, 0].axvline(
        first_los_ns, color="C3", linestyle="--", label="first path"
    )
    axes[1, 0].set_title("LOS anchor output — focused first arrival")
    axes[1, 0].set_xlabel("Fast time [ns]")
    axes[1, 0].set_ylabel("$|r_{\\mathrm{LOS}}[n]|$")
    axes[1, 0].set_xlim(0.0, focus_window_ns)
    axes[1, 0].legend(loc="upper right")
    axes[1, 0].grid(True, alpha=0.3)

    axes[1, 1].plot(
        received_time_s[time_mask] * 1e9,
        np.abs(received_nlos[time_mask]),
        color="C1",
    )
    axes[1, 1].axvline(
        first_nlos_ns, color="C3", linestyle="--", label="first path"
    )
    axes[1, 1].set_title("NLOS anchor output — focused first arrival")
    axes[1, 1].set_xlabel("Fast time [ns]")
    axes[1, 1].set_ylabel("$|r_{\\mathrm{NLOS}}[n]|$")
    axes[1, 1].set_xlim(0.0, focus_window_ns)
    axes[1, 1].legend(loc="upper right")
    axes[1, 1].grid(True, alpha=0.3)

    figure.suptitle(
        f"First-arrival focus window: 0–{focus_window_ns:g} ns", fontsize=14
    )
    figure.savefig(output_path, dpi=180)
    plt.close(figure)


def main(focus_window_ns: float = 20.0) -> None:
    experiment_dir = Path(__file__).resolve().parent
    figures_dir = experiment_dir / "figures"
    figures_dir.mkdir(parents=True, exist_ok=True)

    input_data_path = experiment_dir.parent / "01-uwb-input-signal" / "data.npz"
    if not input_data_path.exists():
        raise FileNotFoundError(
            "Experiment 01 data.npz is missing. Run 01-uwb-input-signal first."
        )

    input_data = np.load(input_data_path)
    input_signal = np.asarray(input_data["signal_bb"], dtype=complex)
    input_time_s = np.asarray(input_data["time_s"], dtype=float)
    sample_rate_hz = float(input_data["sample_rate_hz"])

    h_los, tap_indices, delay_samples, coefficients_los = build_32_tap_channel(
        sample_rate_hz, los=True
    )
    h_nlos, _, _, coefficients_nlos = build_32_tap_channel(
        sample_rate_hz, los=False
    )

    received_los = np.convolve(input_signal, h_los)
    received_nlos = np.convolve(input_signal, h_nlos)
    received_time_s = np.arange(received_los.size) / sample_rate_hz
    delay_ns = delay_samples / sample_rate_hz * 1e9

    frequency_hz, response_los = centered_frequency_response(
        h_los, sample_rate_hz
    )
    _, response_nlos = centered_frequency_response(h_nlos, sample_rate_hz)

    figure_path = figures_dir / "32-tap-los-nlos-channel.png"
    focused_figure_path = figures_dir / "first-arrival-focus.png"
    make_figure(
        input_signal,
        received_los,
        received_nlos,
        input_time_s,
        received_time_s,
        tap_indices,
        delay_ns,
        coefficients_los,
        coefficients_nlos,
        frequency_hz,
        response_los,
        response_nlos,
        figure_path,
    )
    make_first_arrival_figure(
        received_los,
        received_nlos,
        received_time_s,
        delay_ns,
        coefficients_los,
        coefficients_nlos,
        focus_window_ns,
        focused_figure_path,
    )

    results = {
        "channel_type": "fixed 32-delay-bin tapped-delay line",
        "num_delay_bins": NUM_TAPS,
        "tap_spacing_chips": 1,
        "tap_spacing_ns": float(1e9 / CHIP_RATE_HZ),
        "los_first_active_tap": int(tap_indices[np.flatnonzero(np.abs(coefficients_los) > 0)[0]]),
        "nlos_first_active_tap": int(tap_indices[np.flatnonzero(np.abs(coefficients_nlos) > 0)[0]]),
        "nlos_zero_delay_bins": 4,
        "max_delay_ns": float(delay_ns[-1]),
        "sample_rate_hz": sample_rate_hz,
        "input_samples": int(input_signal.size),
        "received_samples": int(received_los.size),
        "los_received_peak": float(np.max(np.abs(received_los))),
        "nlos_received_peak": float(np.max(np.abs(received_nlos))),
        "figure": str(figure_path.relative_to(experiment_dir)),
        "focused_figure": str(focused_figure_path.relative_to(experiment_dir)),
        "focus_window_ns": focus_window_ns,
        "noise_added": False,
    }
    np.savez(
        experiment_dir / "data.npz",
        input_signal=input_signal,
        input_time_s=input_time_s,
        tap_indices=tap_indices,
        delay_samples=delay_samples,
        delay_ns=delay_ns,
        h_los=h_los,
        h_nlos=h_nlos,
        coefficients_los=coefficients_los,
        coefficients_nlos=coefficients_nlos,
        received_los=received_los,
        received_nlos=received_nlos,
        received_time_s=received_time_s,
        frequency_hz=frequency_hz,
        response_los=response_los,
        response_nlos=response_nlos,
        sample_rate_hz=sample_rate_hz,
    )
    (experiment_dir / "results.json").write_text(
        json.dumps(results, indent=2) + "\n", encoding="utf-8"
    )

    print(f"Loaded input:  {input_data_path}")
    print(f"Saved figure:  {figure_path}")
    print(f"Saved focus:   {focused_figure_path}")
    print(f"Saved data:    {experiment_dir / 'data.npz'}")
    print(f"Saved results: {experiment_dir / 'results.json'}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Compare fixed 32-tap LOS and NLOS UWB channels."
    )
    parser.add_argument(
        "--focus-ns",
        type=float,
        default=20.0,
        help="first-arrival visualization window in nanoseconds (default: 20)",
    )
    args = parser.parse_args()
    main(focus_window_ns=args.focus_ns)
