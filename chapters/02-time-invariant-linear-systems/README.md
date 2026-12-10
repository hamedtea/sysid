# Chapter 2 — Time-Invariant Linear Systems

This chapter is based exclusively on:

> Lennart Ljung, *System Identification: Theory for the User*, 2nd edition,
> Prentice Hall, 1999.

The chapter develops the mathematical language used throughout system
identification: impulse responses, transfer functions, disturbances, Fourier
analysis, spectra, ergodicity, and multivariable systems.

## Purpose

The central goal is to move between four views of a system:

1. the time-domain impulse response;
2. the shift-operator representation;
3. the frequency response;
4. the spectrum of the signals.

The main system representation is

```math
y(t)=G(q)u(t)+H(q)e(t).
```

Here, $G(q)$ describes the input-output dynamics and $H(q)e(t)$ describes
additive disturbances.

## Learning objectives

After completing this chapter, you should be able to:

- describe a causal LTI system using its impulse response;
- convert a sampled continuous-time model into a discrete-time model;
- use the shift operators $q$ and $q^{-1}$;
- distinguish $G(q)$, $G(z)$, and $G(e^{\mathrm{i}\omega})$;
- explain gain and phase for sinusoidal inputs;
- compute a finite Fourier transform and a periodogram;
- use Parseval's relation to check signal energy;
- define covariance, cross-covariance, spectrum, and cross-spectrum;
- explain quasi-stationarity and ergodicity;
- derive the spectrum of a filtered white-noise process;
- apply the spectrum transformation theorem;
- understand spectral factorization and ARMA representations;
- extend scalar formulas to multivariable systems.

## Chapter organization

### Section 2.1 — Impulse responses, disturbances, and transfer functions

This section introduces:

- linear, time-invariant, and causal systems;
- the continuous-time impulse response;
- sampling and zero-order-hold inputs;
- additive disturbances;
- filtered white-noise models;
- shift operators and transfer functions;
- poles, zeros, stability, strict stability, and monic filters.

### Section 2.2 — Frequency-domain expressions

This section connects the transfer function to sinusoidal behavior and
introduces:

- the frequency function $G(e^{\mathrm{i}\omega})$;
- gain and phase;
- the finite Fourier transform;
- the discrete Fourier transform;
- roots-of-unity orthogonality;
- the periodogram;
- Parseval's relation;
- filtering of finite records.

### Section 2.3 — Signal spectra

This section develops:

- quasi-stationary signals;
- time-averaged covariance;
- covariance and cross-covariance functions;
- spectra and cross-spectra;
- periodic signals and spectral lines;
- filtered white noise;
- the spectrum transformation theorem;
- spectral factorization;
- AR, MA, and ARMA processes.

### Section 2.4 — Single realizations and ergodicity

This section explains when time averages computed from one measured
realization converge to ensemble averages.

### Section 2.5 — Multivariable systems

The scalar equations are extended to vector signals, transfer-function
matrices, covariance matrices, and spectral-density matrices.

### Section 2.6 — Summary

The chapter concludes with the basic representation

```math
y(t)=G(q)u(t)+H(q)e(t).
```

## Central concept map

The relationships between the main ideas are shown in
[concept-map.md](concept-map.md).

The central chain is

```math
g(k)
\longrightarrow
G(q)
\longrightarrow
G(e^{\mathrm{i}\omega})
\longrightarrow
\Phi_s(\omega)
\longrightarrow
\text{periodogram and identification}.
```

## Key equations

### Impulse response and transfer functions

Equation (2.6) gives the discrete-time impulse-response model:

```math
y(t)=\sum_{k=1}^{\infty}g(k)u(t-k).
```

The transfer operators are

```math
G(q)=\sum_{k=1}^{\infty}g(k)q^{-k},
\qquad
H(q)=\sum_{k=0}^{\infty}h(k)q^{-k}.
```

The noise model is usually normalized as monic:

```math
h(0)=1.
```

These are equations (2.16), (2.18), and (2.31).

### Sinusoidal response

For $u(t)=\cos(\omega t)$,

```math
y(t)=
\left|G(e^{\mathrm{i}\omega})\right|
\cos\left(
\omega t+\arg G(e^{\mathrm{i}\omega})
\right).
```

This is equation (2.33).

### Finite Fourier transform and periodogram

```math
U_N(\omega)
=
\frac{1}{\sqrt{N}}
\sum_{t=1}^{N}u(t)e^{-\mathrm{i}\omega t}.
```

The periodogram is

```math
I_N(\omega)=\frac{1}{N}\left|U_N(\omega)\right|^2.
```

These are equations (2.37) and (2.43).

Parseval's relation provides an energy check:

```math
\sum_{t=1}^{N}\left|u(t)\right|^2
=
\sum_{k=1}^{N}
\left|U_N\left(\frac{2\pi k}{N}\right)\right|^2.
```

This is equation (2.44).

### Spectrum

For a quasi-stationary signal,

```math
\Phi_s(\omega)
=
\sum_{\tau=-\infty}^{\infty}
R_s(\tau)e^{-\mathrm{i}\omega\tau}.
```

This is equation (2.63).

For filtered white noise,

```math
v(t)=H(q)e(t)
\quad\Longrightarrow\quad
\Phi_v(\omega)
=
\lambda\left|H(e^{\mathrm{i}\omega})\right|^2.
```

This is equation (2.70).

The general filtering theorem is

```math
s(t)=G(q)w(t)
\quad\Longrightarrow\quad
\Phi_s(\omega)
=
\left|G(e^{\mathrm{i}\omega})\right|^2
\Phi_w(\omega).
```

This is the result of equations (2.78)--(2.79).

For the disturbed input-output model,

```math
\Phi_y(\omega)
=
\left|G(e^{\mathrm{i}\omega})\right|^2\Phi_u(\omega)
+
\lambda\left|H(e^{\mathrm{i}\omega})\right|^2.
```

This is equation (2.82).

## Synthetic and real-data analysis

Every major concept will be demonstrated in two ways.

### Synthetic data

Synthetic data are generated from a known $G(q)$, $H(q)$, and noise variance.
They are used to verify equations numerically.

Examples include:

- impulse-response sampling;
- sinusoidal gain and phase;
- DFT and Parseval verification;
- periodograms;
- filtered white noise;
- finite-record boundary effects;
- ergodicity through Monte Carlo experiments;
- ARMA processes;
- multivariable spectra.

### Real data

Real data are used to show how the same concepts behave in practice. The
analysis includes:

- time-domain plots;
- mean and trend inspection;
- DFT and periodogram analysis;
- covariance and autocorrelation;
- input-output cross-spectra;
- approximate quasi-stationarity checks;
- comparison with theoretical spectral behavior.

Real data should include synchronized input and output channels, a known
sampling interval, and metadata describing the experiment.

## Simulation folders

The executable experiments are organized as follows:

```text
simulations/
├── 01-impulse-response-sampling/
├── 02-sinusoidal-response/
├── 03-dft-and-parseval/
├── 04-periodogram/
├── 05-filtered-white-noise/
├── 06-finite-record-filtering/
├── 07-ergodicity/
├── 08-mimo-spectra/
├── 09-spectral-factorization-arma/
└── 10-mixed-deterministic-stochastic/
```

Each simulation will eventually contain:

```text
README.md
run_synthetic.py
run_real.py
figures/
```

The synthetic script verifies the theory with known parameters. The real-data
script applies the same analysis to a measured dataset.

## Recommended study order

1. Read the glossary and the basic system block.
2. Study equations (2.6), (2.16), (2.18), and (2.20).
3. Run the impulse-response and sinusoidal-response simulations.
4. Study the DFT, periodogram, and Parseval simulations.
5. Study covariance and spectra.
6. Run the filtered-white-noise experiment.
7. Study Theorem 2.2 and spectral factorization.
8. Finish with ergodicity and multivariable systems.

## Reference

Ljung, L. (1999). *System Identification: Theory for the User*.
Second edition. Prentice Hall.
