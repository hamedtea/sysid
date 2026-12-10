# Chapter 2 Equation Map

This file organizes the principal equations in Chapter 2 of Lennart Ljung's
*System Identification: Theory for the User*, 2nd edition, 1999. The
equations are grouped by concept so that each result can be connected to the
next one.

The main dependency chain is

```math
g(k)
\longrightarrow G(q),H(q)
\longrightarrow G(e^{\mathrm{i}\omega}),H(e^{\mathrm{i}\omega})
\longrightarrow R_s(\tau),\Phi_s(\omega)
\longrightarrow \text{periodograms, spectral models, and identification}.
```

## 1. Impulse responses, sampling, and disturbances

### Continuous-time impulse response — equation (2.1)

For a causal linear time-invariant system,

```math
y(t) = \int_{0}^{\infty} g(\tau)u(t-\tau)\,d\tau.
```

The impulse response $g(\tau)$ completely characterizes the system.

### Sampling — equations (2.2)–(2.5)

At sampling instants $t=kT$,

```math
y(kT) = \int_{0}^{\infty} g(\tau)u(kT-\tau)\,d\tau.
```

For a zero-order-hold input,

```math
u(t)=u_k, \qquad kT\leq t < (k+1)T.
```

Define the sampled impulse response by

```math
g_T(\ell) = \int_{(\ell-1)T}^{\ell T}g(\tau)\,d\tau.
```

Then

```math
y(kT) = \sum_{\ell=1}^{\infty}g_T(\ell)u_{k-\ell}.
```

For a piecewise-constant input, this conversion is exact.

### Discrete-time impulse response — equation (2.6)

Taking the sampling interval as one time unit gives

```math
y(t) = \sum_{k=1}^{\infty}g(k)u(t-k).
```

This is the basic discrete-time LTI input-output relation.

### Additive disturbance — equation (2.8)

Unknown effects are added to the output:

```math
y(t)=\sum_{k=1}^{\infty}g(k)u(t-k)+v(t).
```

The disturbance may represent measurement noise, uncontrolled inputs, or
errors in measured variables.

### Filtered white noise — equations (2.9), (2.13), and (2.14)

The disturbance can be represented as

```math
v(t)=\sum_{k=0}^{\infty}h(k)e(t-k),
```

where $e(t)$ is white noise. If its variance is $\lambda$, and $h(j)=0$ for
$j<0$, then

```math
R_v(\tau)=\lambda\sum_{k=0}^{\infty}h(k)h(k-\tau).
```

The covariance function is

```math
R_v(\tau)=\mathbb{E}\{v(t)v(t-\tau)\}.
```

## 2. Shift operators and transfer functions

### Shift operators — equation (2.15)

The forward and backward shift operators are

```math
qu(t)=u(t+1), \qquad q^{-1}u(t)=u(t-1).
```

### Input transfer function — equations (2.15)–(2.17)

The transfer operator is

```math
G(q)=\sum_{k=1}^{\infty}g(k)q^{-k},
```

so that

```math
y(t)=G(q)u(t).
```

The corresponding complex transfer function is

```math
G(z)=\sum_{k=1}^{\infty}g(k)z^{-k}.
```

Here $q$ is the shift operator and $z$ is the complex variable.

### Noise transfer function — equations (2.18)–(2.20)

The noise filter is

```math
H(q)=\sum_{k=0}^{\infty}h(k)q^{-k},
```

and

```math
v(t)=H(q)e(t).
```

The basic disturbed-system representation is

```math
y(t)=G(q)u(t)+H(q)e(t).
```

### Stability and normalization — equations (2.27)–(2.31)

A filter is stable when its impulse response is absolutely summable:

```math
\sum_{k=1}^{\infty}|g(k)|<\infty.
```

Strict stability requires the stronger condition

```math
\sum_{k=1}^{\infty}k|g(k)|<\infty.
```

A noise filter is monic when

```math
h(0)=1.
```

For a matrix filter, the zero-lag coefficient is the identity matrix.

## 3. Frequency response and finite Fourier analysis

### Sinusoidal input — equations (2.32)–(2.36)

For

```math
u(t)=\cos(\omega t),
```

the steady-state output is

```math
y(t)=\left|G(e^{\mathrm{i}\omega})\right|
\cos\!\left(\omega t+\arg G(e^{\mathrm{i}\omega})\right).
```

Therefore, $|G(e^{\mathrm{i}\omega})|$ is the amplitude gain and
$\arg G(e^{\mathrm{i}\omega})$ is the phase shift.

### Finite Fourier transform — equations (2.37)–(2.42)

For a record $u(1),\ldots,u(N)$, define

```math
U_N(\omega)=\frac{1}{\sqrt{N}}
\sum_{t=1}^{N}u(t)e^{-\mathrm{i}\omega t}.
```

At the DFT frequencies $\omega_k=2\pi k/N$, the inverse transform is

```math
u(t)=\frac{1}{\sqrt{N}}
\sum_{k=1}^{N}U_N(\omega_k)e^{\mathrm{i}\omega_k t}.
```

The roots-of-unity identity

```math
\frac{1}{N}\sum_{k=1}^{N}e^{2\pi\mathrm{i}rk/N}=0,
\qquad r=1,\ldots,N-1,
```

provides the orthogonality used in the reconstruction. The finite Fourier
transform is periodic:

```math
U_N(\omega+2\pi)=U_N(\omega).
```

### Periodogram — equation (2.43)

With the normalized transform above, the periodogram is

```math
I_N(\omega)=\left|U_N(\omega)\right|^2.
```

There is no additional factor $1/N$ in this equation because the transform
already contains $1/\sqrt{N}$.

### Parseval's relation — equation (2.44)

The time-domain energy equals the DFT energy:

```math
\sum_{t=1}^{N}|u(t)|^2
=
\sum_{k=1}^{N}\left|U_N\!\left(\frac{2\pi k}{N}\right)\right|^2.
```

This is an important numerical test for Fourier-transform code.

### Filtering a finite record — Theorem 2.1, equations (2.50)–(2.56)

If

```math
s(t)=G(q)w(t),
```

then, for a finite record,

```math
S_N(\omega)=G(e^{\mathrm{i}\omega})W_N(\omega)+R_N(\omega).
```

The remainder is caused by unknown or missing boundary samples. Under the
theorem's assumptions,

```math
|R_N(\omega)|\leq\frac{2C_wC_G}{\sqrt{N}},
```

where

```math
C_G=\sum_{k=1}^{\infty}k|g(k)|.
```

Thus, the finite-record relation approaches the frequency-response relation
as $N$ increases.

## 4. Quasi-stationarity, covariance, and spectra

### Quasi-stationarity — equations (2.58)–(2.61)

A signal is quasi-stationary when its mean and second-order quantities are
bounded and its time-averaged covariance converges:

```math
R_s(\tau)=\lim_{N\to\infty}
\frac{1}{N}\sum_{t=1}^{N}R_s(t,t-\tau).
```

This definition includes stationary stochastic processes and suitable
deterministic signals.

### Cross-covariance — equation (2.62)

For two jointly quasi-stationary signals,

```math
R_{su}(\tau)=\mathbb{E}\{s(t)u(t-\tau)\}.
```

If this is zero for every lag, the signals are uncorrelated.

### Spectrum — equation (2.63)

The spectrum is the Fourier transform of the covariance function:

```math
\Phi_s(\omega)=\sum_{\tau=-\infty}^{\infty}
R_s(\tau)e^{-\mathrm{i}\omega\tau}.
```

### Cross-spectrum — equation (2.64)

The cross-spectrum is

```math
\Phi_{su}(\omega)=\sum_{\tau=-\infty}^{\infty}
R_{su}(\tau)e^{-\mathrm{i}\omega\tau}.
```

### Inverse Fourier relation — equation (2.65)

The covariance can be recovered from the spectrum:

```math
R_s(\tau)=\frac{1}{2\pi}\int_{-\pi}^{\pi}
\Phi_s(\omega)e^{\mathrm{i}\omega\tau}\,d\omega.
```

## 5. Spectral examples and filtering theorems

### Periodic signals — equation (2.67)

A periodic signal has a line spectrum: its spectrum consists of Dirac-delta
peaks at harmonic frequencies.

### Sinusoid — equations (2.68)–(2.69)

For $u(t)=A\cos(\omega_0t)$,

```math
R_u(\tau)=\frac{A^2}{2}\cos(\omega_0\tau).
```

Its spectrum has two spectral lines at $\omega=\pm\omega_0$:

```math
\Phi_u(\omega)=\frac{A^2}{4}2\pi
\left[\delta(\omega-\omega_0)+\delta(\omega+\omega_0)\right].
```

### Filtered white noise — equation (2.70)

If

```math
v(t)=H(q)e(t),
```

where $e(t)$ is white noise with variance $\lambda$, then

```math
\Phi_v(\omega)=\lambda\left|H(e^{\mathrm{i}\omega})\right|^2.
```

### Mixed deterministic and stochastic signals — equations (2.71)–(2.73)

If

```math
s(t)=u(t)+v(t),
```

where $u(t)$ is deterministic and $v(t)$ is zero-mean stationary noise, and
the cross terms vanish, then

```math
\Phi_s(\omega)=\Phi_u(\omega)+\Phi_v(\omega).
```

### Expected periodogram — equations (2.74)–(2.77)

With the normalized transform and periodogram defined above, the expected
periodogram is the covariance spectrum multiplied by a finite-record window:

```math
\mathbb{E}\{I_N(\omega)\}
=\sum_{\tau=-(N-1)}^{N-1}
\left(1-\frac{|\tau|}{N}\right)
R_s(\tau)e^{-\mathrm{i}\omega\tau}.
```

Equivalently, it is the convolution of the spectrum with the Fejér kernel:

```math
\mathbb{E}\{I_N(\omega)\}
=\frac{1}{2\pi}\int_{-\pi}^{\pi}
\Phi_s(\lambda)F_N(\omega-\lambda)\,d\lambda,
```

where

```math
F_N(\theta)=\frac{1}{N}
\left|\sum_{t=1}^{N}e^{-\mathrm{i}t\theta}\right|^2.
```

As $N$ increases, the Fejér kernel concentrates at zero. This explains why
the periodogram is useful even though a single finite-record periodogram can
be irregular.

### Spectrum transformation theorem — Theorem 2.2, equations (2.78)–(2.80)

If

```math
s(t)=G(q)w(t),
```

and $G(q)$ is stable, then

```math
\Phi_s(\omega)=\left|G(e^{\mathrm{i}\omega})\right|^2\Phi_w(\omega).
```

This is Theorem 2.2. The filter changes the input spectrum by the squared
magnitude of its frequency response.

The cross-spectrum transforms according to

```math
\Phi_{sw}(\omega)=G(e^{\mathrm{i}\omega})\Phi_w(\omega).
```

### Disturbed input-output system — equations (2.81)–(2.83)

For

```math
y(t)=G(q)u(t)+H(q)e(t),
```

with $u(t)$ independent of the white noise $e(t)$,

```math
\Phi_y(\omega)=\left|G(e^{\mathrm{i}\omega})\right|^2\Phi_u(\omega)
+\lambda\left|H(e^{\mathrm{i}\omega})\right|^2.
```

The input-output cross-spectrum is

```math
\Phi_{yu}(\omega)=G(e^{\mathrm{i}\omega})\Phi_u(\omega).
```

## 6. Spectral factorization and ARMA models

### Spectral factorization

A positive rational spectrum can be represented as

```math
\Phi_v(\omega)=\lambda\left|R(e^{\mathrm{i}\omega})\right|^2,
```

where $R(z)$ is a suitable monic, stable, and minimum-phase rational
function. This converts a spectral description into a filtered-white-noise
model.

### ARMA — equations (2.84)–(2.87)

An ARMA process can be written as

```math
v(t)=R(q)e(t)=\frac{C(q)}{A(q)}e(t),
```

or equivalently as

```math
A(q)v(t)=C(q)e(t).
```

Special cases are:

- AR: $C(q)=1$;
- MA: $A(q)=1$;
- ARMA: both $A(q)$ and $C(q)$ are nontrivial.

## 7. Single realizations and ergodicity

### Filtered stochastic component — equation (2.88)

The stochastic component can be represented as

```math
s(t)-m(t)=H_t(q)e(t)=\sum_{k=0}^{\infty}h_t(k)e(t-k).
```

### Ergodicity result — equation (2.89)

Under the stability and moment assumptions of Theorem 2.3, time averages from
one realization converge almost surely to ensemble quantities. In particular,

```math
\frac{1}{N}\sum_{t=1}^{N}s(t)s(t-\tau)
\longrightarrow
\mathbb{E}\{s(t)s(t-\tau)\}.
```

This connects the theoretical spectrum to data from one experiment.

## 8. Multivariable systems

### Matrix system representation — equation (2.90)

For vector input, output, and disturbance,

```math
y(t)=G(q)u(t)+H(q)e(t),
```

where $G(q)$ and $H(q)$ are transfer-function matrices.

### Matrix covariance — equations (2.92)–(2.93)

Covariance and cross-covariance become matrices:

```math
R_s(\tau)=\mathbb{E}\{s(t)s^{\mathsf T}(t-\tau)\},
```

```math
R_{su}(\tau)=\mathbb{E}\{s(t)u^{\mathsf T}(t-\tau)\}.
```

### Matrix spectrum transformation — equation (2.94)

If $s(t)=G(q)u(t)$, then

```math
\Phi_s(\omega)=G(e^{\mathrm{i}\omega})
\Phi_u(\omega)G^{\mathsf T}(e^{-\mathrm{i}\omega}).
```

For real-coefficient transfer matrices,

```math
G^{\mathsf T}(e^{-\mathrm{i}\omega})
=G^{\mathsf H}(e^{\mathrm{i}\omega}),
```

so the scalar magnitude squared is replaced by a matrix product with a
conjugate transpose.

## 9. Chapter summary equations

The final summary collects the basic model:

```math
y(t)=G(q)u(t)+H(q)e(t).
```

The transfer functions are

```math
G(q)=\sum_{k=1}^{\infty}g(k)q^{-k},
\qquad
H(q)=1+\sum_{k=1}^{\infty}h(k)q^{-k}.
```

The output spectrum is obtained by filtering the input spectrum and adding
the filtered disturbance spectrum.

## Suggested study path

1. Study equations (2.1)–(2.20) to understand the system representation.
2. Study equations (2.32)–(2.44) for frequency-domain calculations.
3. Study equations (2.58)–(2.70) for covariance and spectra.
4. Study Theorem 2.2 and equations (2.78)–(2.83) as the central filtering
   result.
5. Study equations (2.84)–(2.89) for ARMA models and ergodicity.
6. Study equations (2.90)–(2.96) for the multivariable extension.

See [concept-map.md](concept-map.md) for the related visual dependency map.
