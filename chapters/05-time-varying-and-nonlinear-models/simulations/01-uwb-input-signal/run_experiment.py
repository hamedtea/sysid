"""Generate and visualize a standards-inspired HRP-UWB baseband preamble.

This experiment deliberately models the known synchronization/preamble signal
at complex baseband.  It is not a bit-exact IEEE 802.15.4 waveform: the exact
preamble code, PRF, pulse shape, SFD, and optional STS depend on the selected
radio profile.  The generated signal is the controlled input used in the
subsequent tag-to-anchor channel simulation.
"""

from __future__ import annotations

import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


CHIP_RATE_HZ = 499.2e6
SAMPLES_PER_CHIP = 32
NUM_CHIPS = 64
PULSE_SIGMA_S = 0.20e-9
PREAMBLE_SEED = 0b1011011


def lfsr_preamble(num_chips: int = NUM_CHIPS, seed: int = PREAMBLE_SEED) -> np.ndarray:
    """Return a reproducible known +/-1 preamble code.

    The sequence is a deterministic pilot for the simulation.  It is not
    claimed to be one of the normative IEEE preamble codes.
    """

    if seed == 0 or seed >= 2**7:
        raise ValueError("seed must be a nonzero 7-bit state")

    state = int(seed)
    chips = np.empty(num_chips, dtype=float)
    for index in range(num_chips):
        chips[index] = 1.0 if (state & 1) else -1.0
        feedback = ((state >> 6) ^ (state >> 5)) & 1
        state = ((state << 1) & 0x7F) | feedback
    return chips


def gaussian_monocycle(
    time_s: np.ndarray, sigma_s: float = PULSE_SIGMA_S
) -> np.ndarray:
    """Return a unit-peak derivative-of-Gaussian UWB pulse."""

    pulse = -(time_s / sigma_s**2) * np.exp(-0.5 * (time_s / sigma_s) ** 2)
    peak = float(np.max(np.abs(pulse)))
    if peak <= 0.0:
        raise ValueError("pulse peak must be positive")
    return pulse / peak


def make_baseband_signal(
    chips: np.ndarray,
    chip_rate_hz: float = CHIP_RATE_HZ,
    samples_per_chip: int = SAMPLES_PER_CHIP,
    sigma_s: float = PULSE_SIGMA_S,
) -> tuple[np.ndarray, np.ndarray, np.ndarray, float]:
    """Create the sampled known-preamble signal.

    Returns ``time_s``, ``signal_bb``, ``pulse``, and the sample rate.
    """

    if samples_per_chip < 8:
        raise ValueError("use at least eight samples per chip")
    if chip_rate_hz <= 0.0:
        raise ValueError("chip rate must be positive")

    chip_period_s = 1.0 / chip_rate_hz
    sample_rate_hz = chip_rate_hz * samples_per_chip
    sample_period_s = 1.0 / sample_rate_hz
    local_time_s = (
        np.arange(samples_per_chip, dtype=float) - samples_per_chip / 2.0
    ) * sample_period_s
    pulse = gaussian_monocycle(local_time_s, sigma_s=sigma_s)

    signal_bb = np.zeros(chips.size * samples_per_chip, dtype=np.complex128)
    for chip_index, chip in enumerate(chips):
        start = chip_index * samples_per_chip
        stop = start + samples_per_chip
        signal_bb[start:stop] += chip * pulse

    time_s = np.arange(signal_bb.size, dtype=float) * sample_period_s
    return time_s, signal_bb, pulse, sample_rate_hz


def centered_spectrum(
    signal: np.ndarray, sample_rate_hz: float
) -> tuple[np.ndarray, np.ndarray]:
    """Return the centered frequency axis and normalized FFT magnitude."""

    frequency_hz = np.fft.fftshift(
        np.fft.fftfreq(signal.size, d=1.0 / sample_rate_hz)
    )
    spectrum = np.fft.fftshift(np.fft.fft(signal))
    magnitude = np.abs(spectrum)
    magnitude /= np.max(magnitude)
    return frequency_hz, magnitude


def make_figure(
    time_s: np.ndarray,
    signal_bb: np.ndarray,
    chips: np.ndarray,
    frequency_hz: np.ndarray,
    magnitude: np.ndarray,
    output_path: Path,
) -> None:
    """Save the preamble-chip, waveform, and spectrum visualization."""

    chip_period_ns = 1.0 / CHIP_RATE_HZ * 1e9
    first_chips = min(16, chips.size)
    waveform_samples = int(first_chips * SAMPLES_PER_CHIP)

    figure, axes = plt.subplots(3, 1, figsize=(11, 9), constrained_layout=True)

    axes[0].stem(
        np.arange(chips.size),
        chips,
        linefmt="C0-",
        markerfmt="C0o",
        basefmt="k-",
    )
    axes[0].set_title("Known UWB synchronization code")
    axes[0].set_xlabel("Chip index")
    axes[0].set_ylabel("Chip value")
    axes[0].set_ylim(-1.35, 1.35)
    axes[0].grid(True, alpha=0.3)

    axes[1].plot(
        time_s[:waveform_samples] * 1e9,
        np.real(signal_bb[:waveform_samples]),
        color="C1",
        linewidth=1.0,
    )
    for chip_index in range(first_chips + 1):
        axes[1].axvline(
            chip_index * chip_period_ns,
            color="0.7",
            linewidth=0.5,
            alpha=0.5,
        )
    axes[1].set_title(
        f"Complex-baseband UWB pulse train (first {first_chips} chips)"
    )
    axes[1].set_xlabel("Fast time [ns]")
    axes[1].set_ylabel("Amplitude")
    axes[1].grid(True, alpha=0.3)

    spectrum_db = 20.0 * np.log10(np.maximum(magnitude, 1e-12))
    axes[2].plot(frequency_hz / 1e9, spectrum_db, color="C2", linewidth=1.0)
    axes[2].set_xlim(-4.0, 4.0)
    axes[2].set_ylim(-80.0, 3.0)
    axes[2].set_title("Normalized two-sided baseband spectrum")
    axes[2].set_xlabel("Frequency [GHz] relative to baseband")
    axes[2].set_ylabel("Magnitude [dB]")
    axes[2].grid(True, alpha=0.3)

    figure.suptitle("Chapter 5 — UWB tag input signal", fontsize=15)
    figure.savefig(output_path, dpi=180)
    plt.close(figure)


def main() -> None:
    experiment_dir = Path(__file__).resolve().parent
    figures_dir = experiment_dir / "figures"
    figures_dir.mkdir(parents=True, exist_ok=True)

    chips = lfsr_preamble()
    time_s, signal_bb, pulse, sample_rate_hz = make_baseband_signal(chips)
    frequency_hz, magnitude = centered_spectrum(signal_bb, sample_rate_hz)
    figure_path = figures_dir / "uwb-input-signal.png"
    make_figure(
        time_s,
        signal_bb,
        chips,
        frequency_hz,
        magnitude,
        figure_path,
    )

    sample_period_s = 1.0 / sample_rate_hz
    results = {
        "waveform_type": "known-preamble unit-peak derivative-of-Gaussian complex-baseband approximation",
        "standards_note": "The code is a reproducible simulation pilot, not a normative IEEE preamble sequence.",
        "chip_rate_hz": CHIP_RATE_HZ,
        "chip_period_s": 1.0 / CHIP_RATE_HZ,
        "samples_per_chip": SAMPLES_PER_CHIP,
        "sample_rate_hz": sample_rate_hz,
        "sample_period_s": sample_period_s,
        "num_chips": int(chips.size),
        "num_samples": int(signal_bb.size),
        "pulse_sigma_s": PULSE_SIGMA_S,
        "rms_amplitude": float(np.sqrt(np.mean(np.abs(signal_bb) ** 2))),
        "peak_amplitude": float(np.max(np.abs(signal_bb))),
        "energy": float(np.sum(np.abs(signal_bb) ** 2) * sample_period_s),
        "figure": str(figure_path.relative_to(experiment_dir)),
    }
    np.savez(
        experiment_dir / "data.npz",
        time_s=time_s,
        chips=chips,
        pulse=pulse,
        signal_bb=signal_bb,
        frequency_hz=frequency_hz,
        spectrum_magnitude=magnitude,
        chip_rate_hz=CHIP_RATE_HZ,
        sample_rate_hz=sample_rate_hz,
    )
    (experiment_dir / "results.json").write_text(
        json.dumps(results, indent=2) + "\n", encoding="utf-8"
    )

    print(f"Saved figure: {figure_path}")
    print(f"Saved data:   {experiment_dir / 'data.npz'}")
    print(f"Saved results:{experiment_dir / 'results.json'}")


if __name__ == "__main__":
    main()
