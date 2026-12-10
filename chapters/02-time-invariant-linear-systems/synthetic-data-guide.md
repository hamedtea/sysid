# Chapter 2 Synthetic-Data Guide

This guide defines how synthetic datasets will be generated for the Chapter 2
simulations. Synthetic data are used when the true system, disturbance model,
and noise variance are known. This makes it possible to verify the equations
numerically before applying the same analysis to real data.

The guide follows the 1999 edition of Ljung's *System Identification: Theory
for the User*.

## 1. Main objective

Every synthetic experiment should connect:

1. a known mathematical system;
2. a generated input and disturbance;
3. an observable output;
4. a numerical comparison with the theoretical result.

The basic model is

```math
y(t)=G(q)u(t)+H(q)e(t).
```

The clean and disturbed outputs are

```math
y_0(t)=G(q)u(t),
```

```math
y(t)=y_0(t)+v(t),
\qquad
v(t)=H(q)e(t).
```

## 2. Reproducibility rules

Every synthetic script must:

- use an explicit random seed;
- record all system and noise parameters;
- record the sampling interval and number of samples;
- use a burn-in period for stochastic filters;
- save the generated data and metadata separately;
- reproduce the same result when run twice with the same seed.

The default configuration is

```math
N=4096,
\qquad
T=1,
\qquad
N_{burn}=1000,
\qquad
\text{seed}=42.
```

The burn-in samples are generated but discarded before analysis so that the
filtered noise is not dominated by an artificial zero initial condition.

## 3. Canonical scalar system

The standard synthetic system is

```math
G(q)
=
\frac{0.8q^{-1}}{1-0.6q^{-1}},
```

with disturbance model

```math
H(q)
=
\frac{1}{1-0.7q^{-1}}.
```

The poles are $0.6$ and $0.7$, so both filters are stable. The noise model is
monic because its zero-lag coefficient is $h(0)=1$.

Let

```math
e(t)\sim\mathcal{N}(0,\lambda),
\qquad
\lambda=0.25.
```

The output is

```math
y(t)
=
\frac{0.8q^{-1}}{1-0.6q^{-1}}u(t)
+
\frac{1}{1-0.7q^{-1}}e(t).
```

## 4. Input signals

| Input | Definition | Main use |
|---|---|---|
| Impulse | $u(0)=1$, otherwise $u(t)=0$ | Impulse response and sampling |
| Sinusoid | $u(t)=A\cos(\omega_0t)$ | Gain and phase |
| Periodic signal | Repeated finite pattern | Spectral lines |
| Broadband random input | Zero-mean random sequence | Spectrum transformation |
| Multisine | Sum of selected sinusoids | Frequency-domain visualization |

For sinusoidal experiments, choose a DFT-grid frequency:

```math
\omega_0=\frac{2\pi r}{N},
```

where $r$ is an integer. This prevents spectral leakage in the ideal finite
record experiment.

## 5. Noise generation

Generate white noise using a local random-number generator:

```python
rng = np.random.default_rng(seed)
e = np.sqrt(lambda_e) * rng.standard_normal(N_total)
```

The filtered disturbance is then generated from

```math
v(t)=H(q)e(t).
```

For the canonical first-order noise model,

```math
H(q)=\frac{1}{1-0.7q^{-1}},
```

the difference equation is

```math
v(t)=0.7v(t-1)+e(t).
```

## 6. Data-generation workflow

Each synthetic experiment should:

1. create the time vector;
2. generate the input $u(t)$;
3. generate white noise $e(t)$;
4. filter $e(t)$ to obtain $v(t)$;
5. filter $u(t)$ to obtain the clean output $y_0(t)$;
6. add the disturbance to obtain $y(t)$;
7. remove burn-in samples;
8. calculate theoretical quantities;
9. calculate empirical quantities;
10. plot and compare the results;
11. save the data and metadata.

The saved arrays should use the names

```math
t,quad u,quad e,quad v,quad y_0,quad y.
```

## 7. Simulation map

| Simulation | Synthetic experiment | Theoretical result |
|---|---|---|
| 01 Impulse response and sampling | Generate a continuous impulse response and integrate it over sampling intervals. | Equations (2.1)-(2.6) |
| 02 Sinusoidal response | Apply $u(t)=A\cos(\omega t)$ to a known $G(q)$. | Equations (2.33)-(2.36) |
| 03 DFT and Parseval | Generate a finite signal and calculate its DFT. | Equations (2.37)-(2.44) |
| 04 Periodogram | Generate a sinusoid and a periodic signal. | Equations (2.43), (2.46), and (2.49) |
| 05 Filtered white noise | Filter white noise through $H(q)$. | Equation (2.70) |
| 06 Finite-record filtering | Filter a finite record and measure boundary error. | Theorem 2.1, equations (2.50)-(2.56) |
| 07 Ergodicity | Generate many realizations and compare time and ensemble averages. | Theorem 2.3, equations (2.88)-(2.89) |
| 08 MIMO spectra | Generate vector inputs and outputs using matrix filters. | Equations (2.90)-(2.96) |
| 09 Spectral factorization and ARMA | Generate an ARMA process from $A(q)$ and $C(q)$. | Equations (2.84)-(2.87) |
| 10 Mixed signal | Add deterministic and stochastic components. | Equations (2.71)-(2.73) |

## 8. Expected verification checks

### Impulse response

The simulated impulse response should agree with the coefficients of $G(q)$.
For a stable system, it should decay toward zero.

### Sinusoidal response

After transients have decayed, estimate the output amplitude and phase. They
should agree with

```math
\left|G(e^{\mathrm{i}\omega_0})\right|
```

and

```math
\arg G(e^{\mathrm{i}\omega_0}).
```

### Parseval

The relative energy error should be close to numerical precision:

```math
\epsilon_{Parseval}
=
\frac{
\left|
\sum_t|u(t)|^2
-
\sum_k|U_N(\omega_k)|^2
\right|
}{
\sum_t|u(t)|^2
}.
```

### Filtered white noise

The estimated spectrum should have the same shape as

```math
\Phi_v(\omega)
=
\lambda
\left|H(e^{\mathrm{i}\omega})\right|^2.
```

Pointwise agreement is not expected for one finite realization. Averaging
multiple realizations or smoothing the periodogram should improve the
comparison.

### Finite-record filtering

For each frequency, verify that

```math
|R_N(\omega)|
\le
\frac{2C_wC_G}{\sqrt{N}},
```

where

```math
C_G=\sum_{k=1}^{\infty}k|g(k)|.
```

### Ergodicity

For increasing $N$, compare the sample covariance

```math
\widehat R_N(\tau)
=
\frac{1}{N}
\sum_{t=1}^{N}y(t)y(t-\tau)
```

with the ensemble covariance obtained from many independent realizations.

## 9. Dataset format

Generated datasets should be stored as

```text
datasets/ch02/synthetic/<dataset-name>/
├── data.npz
├── metadata.yaml
└── README.md
```

The data.npz file may contain:

```text
t, u, e, v, y0, y
```

The metadata file should record:

```yaml
source: synthetic
chapter: 2
sampling_interval: 1.0
number_of_samples: 4096
burn_in: 1000
random_seed: 42
noise_variance: 0.25
input_type: sinusoid
system:
  G: "0.8 q^-1 / (1 - 0.6 q^-1)"
  H: "1 / (1 - 0.7 q^-1)"
```

## 10. Python organization

Reusable functions belong in:

```text
src/sysid/ch02/
├── systems.py
├── synthetic.py
├── fourier.py
├── spectra.py
├── ergodicity.py
└── plotting.py
```

The simulation entry points belong in:

```text
chapters/02-time-invariant-linear-systems/simulations/
```

Each simulation should have:

```text
README.md
run_synthetic.py
run_real.py
figures/
```

The synthetic script must not depend on a real dataset. It should generate all
required signals from the parameters written in the script or configuration
file.

## 11. Recommended execution order

1. Generate the canonical scalar dataset.
2. Verify the impulse response.
3. Verify sinusoidal gain and phase.
4. Verify DFT and Parseval.
5. Compare the periodogram with known spectral lines.
6. Compare filtered-noise estimates with the theoretical spectrum.
7. Test finite-record error bounds.
8. Study ergodicity using repeated realizations.
9. Extend the experiments to ARMA and MIMO systems.

The corresponding theory is documented in
[equation-map.md](equation-map.md), and the concepts are connected in
[concept-map.md](concept-map.md).
