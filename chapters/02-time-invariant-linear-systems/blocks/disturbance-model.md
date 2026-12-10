# Disturbance Model

This block extends the basic LTI system by representing unknown effects at the
output. The model separates the controllable input-output mechanism from a
stochastic disturbance mechanism.

## 1. Additive disturbance

The first representation is

$$
y(t)=G(q)u(t)+v(t),
\qquad\text{(2.8)}
$$

where $v(t)$ collects effects that are not explained by the measured input.
Examples include measurement noise, unmeasured inputs, environmental effects,
and errors introduced by treating measured inputs as the actual inputs.

The additive-output assumption is a modeling choice. If the measurement noise
enters before the system or corrupts the input, the resulting model may need a
different structure.

## 2. Filtered-white-noise representation

A useful stochastic description of the disturbance is

$$
v(t)=\sum_{k=0}^{\infty}h(k)e(t-k).
\qquad\text{(2.9)}
$$

where $e(t)$ is a sequence of independent random variables with zero mean and
variance $λ$. In operator notation, equation (2.9) is $v(t)=H(q)e(t)$; the
disturbance filter is

$$
H(q)=\sum_{k=0}^{\infty}h(k)q^{-k}.
\qquad\text{(2.18)}
$$

For normalization, Ljung usually chooses the filter to be monic:

$$
h(0)=1.
\qquad\text{(2.31)}
$$

This does not restrict the disturbance model because a scale factor can be
moved between $h(0)$ and the variance $λ$.

Combining the deterministic and stochastic parts gives the basic model

$$
y(t)=G(q)u(t)+H(q)e(t).
\qquad\text{(2.20)}
$$

The Chapter 2 summary writes the same model as equation (2.97).

## 3. Covariance of the disturbance

For a zero-mean white noise sequence,

$$
E[e(t)e(t-r)]=λ\thinspace δ(r),
$$

where $δ(r)$ is one for $r=0$ and zero otherwise. The filtered disturbance
has covariance

$$
R_v(r)=E[v(t)v(t-r)]
      =λ\sum_{k=0}^{\infty}h(k)h(k-r),
\qquad\text{(2.13)}
$$

with $h(k)=0$ for $k<0$. Equation (2.14) defines this quantity as the
covariance function. The covariance depends only on the lag $r$, which is why
this model produces a stationary disturbance when the filter is stable.

## 4. Spectral interpretation

The disturbance spectrum is

$$
Φ_v(ω)=λ\left|H(e^{iω})\right|^2.
$$

Thus, $e(t)$ supplies broadband excitation and $H(q)$ shapes its temporal
dependence. A flat spectrum corresponds to white noise; a frequency-dependent
$H(e^{iω})$ produces colored noise.

## 5. Conceptual block

```mermaid
flowchart LR
    U["Input u(t)"] --> G["Process G(q)"]
    E["White noise e(t)"] --> H["Disturbance filter H(q)"]
    G --> S["Add y(t)"]
    H --> S
    S --> Y["Output y(t)"]
```

The two paths should not be confused: $G(q)$ maps the measured input to the
output, whereas $H(q)$ maps the unmeasured innovation to the disturbance.

## 6. Repository connections

- 05-filtered-white-noise: verifies $v(t)=H(q)e(t)$ and its spectrum.
- 07-ergodicity: compares ensemble covariance and one-realization estimates.
- 10-mixed-deterministic-stochastic: combines a deterministic component
  $G(q)u(t)$ with filtered noise.
- frequency-domain-model.md: derives the output spectrum from this model.

## References in Ljung (1999)

Section 2.1, equations (2.8)--(2.14), (2.18)--(2.20), and (2.31); Section 2.3,
equations (2.63), (2.70), and (2.78)--(2.83).
