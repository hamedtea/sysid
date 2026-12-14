"""Pass the Experiment 01 UWB input through a fixed multipath channel."""

from __future__ import annotations

import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


PATH_DELAY_NS = np.array([0.0, 3.5, 7.0])
PATH_GAINS = np.array([1.0, 0.55, 0.30])
PATH_PHASES_RAD = np.array([0.0, 0.8 * np.pi, -0.4 * np.pi])
FFT_LENGTH = 4096


def build_fixed_channel(
    sample_rate_hz: float,
    delay_ns: np.ndarray = PATH_DELAY_NS,
    gains: np.ndarray = PATH_GAINS,
    phases_rad: np.ndarray = PATH_PHASES_RAD,
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Build a fixed complex FIR channel from path delays and coefficients."""

    delay_samples = np.rint(delay_ns * 1e-9 * sample_rate_hz).astype(int)
    coefficients = gains * np.exp(1j * phases_rad)
    impulse_response = np.zeros(delay_samples.max() + 1, dtype=complex)
    np.add.at(impulse_response, delay_samples, coefficients)
    return impulse_response, delay_samples, coefficients


def channel_frequency_response(
    impulse_response: np.ndarray,
    sample_rate_hz: float,
    fft_length: int = FFT_LENGTH,
) -> tuple[np.ndarray, np.ndarray]:
    """Return the centered frequency axis and fixed-channel response."""

    frequency_hz = np.fft.fftshift(
        np.fft.fftfreq(fft_length, d=1.0 / sample_rate_hz)
    )
    response = np.fft.fftshift(np.fft.fft(impulse_response, n=fft_length))
    return frequency_hz, response


def make_figure(
    input_signal: np.ndarray,
    received_signal: np.ndarray,
    input_time_s: np.ndarray,
    received_time_s: np.ndarray,
    impulse_response: np.ndarray,
    delay_ns: np.ndarray,
    coefficients: np.ndarray,
    frequency_hz: np.ndarray,
    channel_response: np.ndarray,
    output_path: Path,
) -> None:
    """Save the fixed-channel and anchor-received-signal visualization."""

    first_window_ns = min(45.0, received_time_s[-1] * 1e9)
    received_window = received_time_s * 1e9 <= first_window_ns
    input_window = input_time_s * 1e9 <= first_window_ns

    figure, axes = plt.subplots(4, 1, figsize=(11, 12), constrained_layout=True)

    axes[0].stem(
        delay_ns,
        np.abs(coefficients),
        linefmt="C0-",
        markerfmt="C0o",
        basefmt="k-",
    )
    for delay, coefficient in zip(delay_ns, coefficients):
        axes[0].annotate(
            f"{delay:g} ns",
            xy=(delay, abs(coefficient)),
            xytext=(5, 8),
            textcoords="offset points",
        )
    axes[0].set_title("Fixed three-path channel impulse response")
    axes[0].set_xlabel("Path delay [ns]")
    axes[0].set_ylabel("Path magnitude")
    axes[0].grid(True, alpha=0.3)

    axes[1].plot(
        input_time_s[input_window] * 1e9,
        np.real(input_signal[input_window]),
        label="tag input $\\Re\\{s[n]\\}$",
        color="C1",
        linewidth=1.0,
    )
    axes[1].plot(
        received_time_s[received_window] * 1e9,
        np.real(received_signal[received_window]),
        label="anchor received $\\Re\\{r[n]\\}$",
        color="C0",
        linewidth=1.0,
    )
    axes[1].plot(
        received_time_s[received_window] * 1e9,
        np.imag(received_signal[received_window]),
        label="anchor received $\\Im\\{r[n]\\}$",
        color="C2",
        linewidth=1.0,
        alpha=0.85,
    )
    axes[1].set_title("Tag input and anchor received signal: first 45 ns")
    axes[1].set_xlabel("Fast time [ns]")
    axes[1].set_ylabel("Amplitude")
    axes[1].legend(loc="upper right")
    axes[1].grid(True, alpha=0.3)

    axes[2].plot(
        received_time_s * 1e9,
        np.abs(received_signal),
        color="C3",
        linewidth=1.0,
    )
    axes[2].set_title("Complete received complex-baseband envelope")
    axes[2].set_xlabel("Fast time [ns]")
    axes[2].set_ylabel(r"$|r[n]|$")
    axes[2].grid(True, alpha=0.3)

    magnitude_db = 20.0 * np.log10(
        np.maximum(np.abs(channel_response), 1e-12)
    )
    phase_rad = np.unwrap(np.angle(channel_response))
    axes[3].plot(
        frequency_hz / 1e9,
        magnitude_db,
        label=r"$20\log_{10}|H(e^{\mathrm{i}\omega})|$",
        color="C4",
    )
    axes[3].plot(
        frequency_hz / 1e9,
        phase_rad,
        label=r"$\arg H(e^{\mathrm{i}\omega})$ [rad]",
        color="C5",
        alpha=0.8,
    )
    axes[3].set_xlim(-4.0, 4.0)
    axes[3].set_title("Fixed-channel frequency response")
    axes[3].set_xlabel("Baseband frequency [GHz]")
    axes[3].set_ylabel("Magnitude [dB] / phase [rad]")
    axes[3].legend(loc="best")
    axes[3].grid(True, alpha=0.3)

    figure.suptitle("Chapter 5 — UWB signal received through a fixed multipath channel")
    figure.savefig(output_path, dpi=180)
    plt.close(figure)


def main() -> None:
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

    impulse_response, delay_samples, coefficients = build_fixed_channel(
        sample_rate_hz
    )
    received_signal = np.convolve(input_signal, impulse_response)
    received_time_s = np.arange(received_signal.size) / sample_rate_hz
    frequency_hz, channel_response = channel_frequency_response(
        impulse_response, sample_rate_hz
    )

    figure_path = figures_dir / "fixed-multipath-channel.png"
    make_figure(
        input_signal,
        received_signal,
        input_time_s,
        received_time_s,
        impulse_response,
        PATH_DELAY_NS,
        coefficients,
        frequency_hz,
        channel_response,
        figure_path,
    )

    sample_period_s = 1.0 / sample_rate_hz
    results = {
        "channel_type": "fixed three-path complex FIR channel",
        "path_delay_ns": PATH_DELAY_NS.tolist(),
        "path_delay_samples": delay_samples.tolist(),
        "path_gains": PATH_GAINS.tolist(),
        "path_phases_rad": PATH_PHASES_RAD.tolist(),
        "sample_rate_hz": sample_rate_hz,
        "input_samples": int(input_signal.size),
        "received_samples": int(received_signal.size),
        "input_duration_ns": float(input_time_s[-1] * 1e9),
        "received_duration_ns": float(received_time_s[-1] * 1e9),
        "received_peak_amplitude": float(np.max(np.abs(received_signal))),
        "received_energy": float(
            np.sum(np.abs(received_signal) ** 2) * sample_period_s
        ),
        "figure": str(figure_path.relative_to(experiment_dir)),
        "noise_added": False,
    }
    np.savez(
        experiment_dir / "data.npz",
        input_signal=input_signal,
        input_time_s=input_time_s,
        impulse_response=impulse_response,
        delay_samples=delay_samples,
        delay_ns=PATH_DELAY_NS,
        path_coefficients=coefficients,
        received_signal=received_signal,
        received_time_s=received_time_s,
        frequency_hz=frequency_hz,
        channel_response=channel_response,
        sample_rate_hz=sample_rate_hz,
    )
    (experiment_dir / "results.json").write_text(
        json.dumps(results, indent=2) + "\n", encoding="utf-8"
    )

    print(f"Loaded input:  {input_data_path}")
    print(f"Saved figure:  {figure_path}")
    print(f"Saved data:    {experiment_dir / 'data.npz'}")
    print(f"Saved results: {experiment_dir / 'results.json'}")


if __name__ == "__main__":
    main()
