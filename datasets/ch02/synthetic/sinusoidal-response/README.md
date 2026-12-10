# Chapter 2 synthetic dataset — sinusoidal response

This folder contains the deterministic input-output record used by
Simulation 02, which verifies the sinusoidal-response results in
equations (2.32)--(2.36) of Ljung (1999).

## System

The discrete-time system is

```math
G(q)=\frac{0.8q^{-1}}{1-0.6q^{-1}},
```

or, equivalently,

```math
y(k)=0.6y(k-1)+0.8u(k-1).
```

The input is a DFT-grid sinusoid:

```math
u(k)=A\cos(\omega_0 k+\phi_u),
\qquad
\omega_0=\frac{2\pi r}{N}.
```

The selected parameters are

```math
A=1,\qquad \phi_u=0,\qquad N=2048,\qquad r=64.
```

Thus,

```math
\omega_0=\frac{2\pi(64)}{2048}
=\frac{\pi}{16}
\approx 0.19635\ \mathrm{rad/sample}.
```

## Files

- `data.npz` contains `k`, `t`, `u`, `y`, and the theoretical
  steady-state output `y_steady`.
- `metadata.json` records the system, input, sampling, and burn-in
  parameters.
- `generate_data.py` regenerates the dataset deterministically.

The 200 discarded burn-in samples remove the transient caused by the
zero initial state. The retained record is therefore in sinusoidal steady
state up to floating-point precision.

## Generate the dataset

From the repository root:

```text
python datasets/ch02/synthetic/sinusoidal-response/generate_data.py
```

The analysis script in the corresponding simulation folder loads this
dataset; it does not regenerate the data implicitly.
