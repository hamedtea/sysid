# Chapter 2 — Time-Invariant Linear Systems

This chapter is based on Lennart Ljung, *System Identification: Theory for
the User*, 2nd edition, Prentice Hall, 1999.

The chapter develops the mathematical language used throughout system
identification: impulse responses, transfer functions, disturbances, Fourier
analysis, spectra, ergodicity, and multivariable systems.

## Purpose

The central goal is to move between four descriptions of a system:

1. the time-domain impulse response;
2. the shift-operator representation;
3. the frequency response;
4. the spectrum of the signals.

The main disturbed input-output model is

```math
y(t) = G(q)u(t) + H(q)e(t).
```

Here, $G(q)$ describes the input-output dynamics and $H(q)e(t)$ describes
the additive disturbance.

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
- derive the spectrum of filtered white noise;
- apply the spectrum transformation theorem;
- understand spectral factorization and ARMA representations;
- extend scalar formulas to multivariable systems.

## Chapter organization

### Section 2.1 — Impulse responses, disturbances, and transfer functions

This section introduces linear, time-invariant, and causal systems; continuous-
and discrete-time impulse responses; zero-order-hold sampling; disturbances;
filtered white-noise models; shift operators; transfer functions; poles; zeros;
stability; strict stability; and monic filters.

### Section 2.2 — Frequency-domain expressions

This section connects transfer functions to sinusoidal behavior and introduces
the frequency function $G(e^{\mathrm{i}\omega})$, gain, phase, the finite
Fourier transform, the DFT, roots-of-unity orthogonality, the periodogram,
Parseval's relation, and finite-record filtering.

### Section 2.3 — Signal spectra

This section develops quasi-stationarity, covariance, cross-covariance,
spectra, cross-spectra, spectral lines, filtered white noise, spectrum
transformation, spectral factorization, and AR, MA, and ARMA processes.

### Section 2.4 — Single realizations and ergodicity

This section explains when time averages computed from one measured
realization converge to ensemble averages.

### Section 2.5 — Multivariable systems

The scalar equations are extended to vector signals, transfer-function
matrices, covariance matrices, and spectral-density matrices.

### Section 2.6 — Summary

The chapter returns to the disturbed input-output representation

```math
y(t) = G(q)u(t) + H(q)e(t).
```

## Central concept map

See [concept-map.md](concept-map.md) for the visual dependency map.

The central chain is

```math
g(k)
\longrightarrow G(q)
\longrightarrow G(e^{\mathrm{i}\omega})
\longrightarrow \Phi_s(\omega)
\longrightarrow \text{periodogram and identification}.
```

## Principal equations

### Impulse response and transfer functions

Equation (2.6) gives the discrete-time impulse-response model:

```math
y(t) = \sum_{k=1}^{\infty} g(k)u(t-k).
```

The transfer operators are

```math
G(q) = \sum_{k=1}^{\infty} g(k)q^{-k},
\qquad
H(q) = \sum_{k=0}^{\infty} h(k)q^{-k}.
```

The usual monic normalization for the noise filter is

```math
h(0) = 1.
```

These are equations (2.16), (2.18), and (2.31).

### Sinusoidal response

For $u(t)=\cos(\omega t)$, the steady-state response is

```math
y(t) = \left|G(e^{\mathrm{i}\omega})\right|
\cos\!\left(\omega t + \arg G(e^{\mathrm{i}\omega})\right).
```

This is equation (2.33).

### Finite Fourier transform, periodogram, and Parseval

The normalized finite Fourier transform is

```math
U_N(\omega) = \frac{1}{\sqrt{N}}
\sum_{t=1}^{N} u(t)e^{-\mathrm{i}\omega t}.
```

With Ljung's normalization, the periodogram is

```math
I_N(\omega) = \left|U_N(\omega)\right|^2.
```

These are equations (2.37) and (2.43). There is no additional factor $1/N$
in (2.43), because the factor $1/\sqrt{N}$ is already present in
$U_N(\omega)$.

Parseval's relation is

```math
\sum_{t=1}^{N}\left|u(t)\right|^2
=
\sum_{k=1}^{N}
\left|U_N\!\left(\frac{2\pi k}{N}\right)\right|^2.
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

This is equation (2.63). For filtered white noise,

```math
v(t)=H(q)e(t)
\quad\Longrightarrow\quad
\Phi_v(\omega)=\lambda\left|H(e^{\mathrm{i}\omega})\right|^2.
```

This is equation (2.70). The general filtering theorem gives

```math
s(t)=G(q)w(t)
\quad\Longrightarrow\quad
\Phi_s(\omega)=\left|G(e^{\mathrm{i}\omega})\right|^2\Phi_w(\omega).
```

This is the result of equations (2.78)–(2.79).

## Synthetic and real-data analysis

Every major concept is intended to be demonstrated with both synthetic and
real data.

### Synthetic data

Synthetic data are generated from known $G(q)$, $H(q)$, and noise variance.
They are used to verify the equations numerically. The experiments cover
impulse-response sampling, sinusoidal gain and phase, DFT and Parseval,
periodograms, filtered white noise, finite-record effects, ergodicity, ARMA
processes, and multivariable spectra.

### Real data

Real-data analysis should include time-domain plots, mean and trend checks,
DFT and periodogram analysis, covariance and autocorrelation, input-output
cross-spectra, approximate quasi-stationarity checks, and comparison with
theoretical spectral behavior.

Real data should contain synchronized input and output channels, a known
sampling interval, and metadata describing the experiment.

## Simulation folders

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

The completed experiments are:

- [Impulse response and sampling](simulations/01-impulse-response-sampling/),
  equations (2.1)–(2.6);
- [Sinusoidal response](simulations/02-sinusoidal-response/), equations
  (2.32)–(2.36);
- [DFT and Parseval](simulations/03-dft-and-parseval/), equations
  (2.37)–(2.44);
- [Periodogram](simulations/04-periodogram/), equation (2.43);
- [Filtered white noise](simulations/05-filtered-white-noise/), equation
  (2.70);
- [Finite-record filtering](simulations/06-finite-record-filtering/),
  Theorem 2.1 and equations (2.50)–(2.56);
- [Ergodicity](simulations/07-ergodicity/), Theorem 2.3 and equation (2.89);
- [MIMO spectra](simulations/08-mimo-spectra/), equations (2.90)–(2.96);
- [Spectral factorization and ARMA](simulations/09-spectral-factorization-arma/),
  equations (2.84)–(2.87);
- [Mixed deterministic and stochastic signal](simulations/10-mixed-deterministic-stochastic/),
  equations (2.71)–(2.73).

Each experiment contains a README, an analysis script, saved figures,
machine-readable results, and verification tests. Reusable source records are
stored under `datasets/ch02/synthetic/`.

## Recommended study order

1. Read the glossary and the basic system block.
2. Study equations (2.6), (2.16), (2.18), and (2.20).
3. Run the impulse-response and sinusoidal-response experiments.
4. Study the DFT, periodogram, and Parseval experiments.
5. Study covariance and spectra.
6. Run the filtered-white-noise experiment.
7. Study Theorem 2.2 and spectral factorization.
8. Finish with ergodicity and multivariable systems.

## Reference

Ljung, L. (1999). *System Identification: Theory for the User*. 2nd ed.
Prentice Hall.
