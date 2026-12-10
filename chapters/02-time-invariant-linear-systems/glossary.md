# Chapter 2 Glossary

This glossary follows Chapter 2 of Lennart Ljung's *System Identification:
Theory for the User*, 2nd edition, 1999.

Each entry gives the meaning of the concept, its notation, its principal
equation reference, and its related analysis. The entries are written as
headings and bullet lists rather than a Markdown table so that inline
mathematics remains reliable on GitHub.

See [equation-map.md](equation-map.md) for the complete equation map and
[concept-map.md](concept-map.md) for the logical dependency diagram.

## 1. System concepts

### Linear system

- Meaning: A system satisfying superposition. The response to
  $a u_1+b u_2$ is $a y_1+b y_2$.
- Related equations: The impulse-response relations in (2.1) and (2.6).
- Related analysis: Impulse response.

### Time-invariant system

- Meaning: A time shift in the input produces the same time shift in the
  output.
- Notation: $u(t)\mapsto y(t)$ implies
  $u(t-t_0)\mapsto y(t-t_0)$.
- Related analysis: Transfer functions.

### Causal system

- Meaning: The output at time $t$ depends only on present and past inputs.
- Notation: $g(\tau)=0$ for $\tau<0$.
- Related analysis: Impulse response.

### Impulse response

- Meaning: The output produced by an impulse. It completely characterizes a
  causal LTI system.
- Notation: $g(\tau)$ in continuous time and $g(k)$ in discrete time.
- Related equations: (2.1) and (2.6).

### Sampling interval

- Meaning: The time between two consecutive measurements.
- Notation: $t_k=kT$.
- Related equations: (2.2)–(2.5).

### Zero-order hold

- Meaning: The input remains constant between two sampling instants.
- Notation: $u(t)=u_k$ for $kT\leq t<(k+1)T$.
- Related analysis: Simulation 01.

### Sampled impulse response

- Meaning: The impulse response after sampling a continuous-time system.
- Notation:

  ```math
  g_T(\ell)=\int_{(\ell-1)T}^{\ell T}g(\tau)\,d\tau.
  ```

- Related equations: (2.4)–(2.5).

### Disturbance

- Meaning: An unknown effect added to the system output, such as measurement
  noise or an uncontrolled input.
- Notation:

  ```math
  y(t)=G(q)u(t)+v(t).
  ```

- Related analysis: Disturbance model.

### White noise

- Meaning: A zero-mean sequence with uncorrelated samples and variance
  $\lambda$.
- Notation:

  ```math
  \mathbb{E}\{e(t)e(t-\tau)\}=\lambda\delta_\tau.
  ```

- Related analysis: Filtered-white-noise simulation.

### Filtered white noise

- Meaning: A disturbance obtained by passing white noise through a linear
  filter.
- Notation:

  ```math
  v(t)=H(q)e(t).
  ```

- Related equations: (2.9), (2.13), and (2.14).
- Related analysis: Simulation 05.

### Stochastic process

- Meaning: A time-indexed collection of random variables.
- Notation: $\{e(t)\}$ or $\{v(t)\}$.
- Related analysis: Covariance and spectrum.

### Realization

- Meaning: One observed numerical sequence produced by a stochastic process.
- Notation: A measured record $s(1),\ldots,s(N)$.
- Related analysis: Ergodicity and Simulation 07.

## 2. Operators and transfer functions

### Forward shift

- Meaning: Moves a sequence one sample forward.
- Notation: $q u(t)=u(t+1)$.
- Related equation: (2.15).

### Backward shift

- Meaning: Delays a sequence by one sample.
- Notation: $q^{-1}u(t)=u(t-1)$.
- Related equation: (2.15).

### Transfer operator

- Meaning: An operator formed from impulse-response coefficients.
- Notation:

  ```math
  G(q)=\sum_{k=1}^{\infty}g(k)q^{-k}.
  ```

- Related equations: (2.15)–(2.16).

### Transfer function

- Meaning: The complex-variable representation of the transfer operator.
- Notation:

  ```math
  G(z)=\sum_{k=1}^{\infty}g(k)z^{-k}.
  ```

- Related equation: (2.17).

### Noise transfer function

- Meaning: The filter that shapes white noise into a disturbance.
- Notation:

  ```math
  H(q)=\sum_{k=0}^{\infty}h(k)q^{-k}.
  ```

- Related equations: (2.18)–(2.20).

### Basic system model

- Meaning: Input-output dynamics plus an additive disturbance.
- Notation:

  ```math
  y(t)=G(q)u(t)+H(q)e(t).
  ```

- Related equations: (2.20) and the Chapter 2 summary.

### Frequency function

- Meaning: The transfer function evaluated on the unit circle.
- Notation: $G(e^{\mathrm{i}\omega})$.
- Related equations: (2.34)–(2.36).

### Frequency response

- Meaning: The complex response of a system at frequency $\omega$.
- Notation: $G(e^{\mathrm{i}\omega})$.
- Related analysis: Sinusoidal-response simulation.

### Gain

- Meaning: The amplitude multiplication applied to a sinusoidal input.
- Notation: $\lvert G(e^{\mathrm{i}\omega})\rvert$.
- Related equation: (2.33).

### Phase shift

- Meaning: The phase displacement applied to a sinusoidal input.
- Notation: $\arg G(e^{\mathrm{i}\omega})$.
- Related equation: (2.33).

### Pole

- Meaning: A value of $z$ at which a rational transfer function becomes
  unbounded.
- Notation: Usually a zero of the denominator polynomial.
- Related analysis: Stability and pole-zero plots.

### Zero

- Meaning: A value of $z$ at which a transfer function is zero.
- Notation: $G(z)=0$.
- Related analysis: Frequency response and spectral factorization.

## 3. Stability and normalization

### Stable filter

- Meaning: A filter with an absolutely summable impulse response.
- Condition:

  ```math
  \sum_{k=1}^{\infty}\lvert g(k)\rvert<\infty.
  ```

- Consequence: BIBO stability for a causal LTI filter.
- Related equations: (2.27)–(2.30).

### BIBO stability

- Meaning: Every bounded input produces a bounded output.
- Condition: Absolute summability of the impulse response is a sufficient
  condition for a causal LTI system.
- Related analysis: Stability and finite-record filtering.

### Strictly stable filter

- Meaning: A stronger stability condition used in finite-record bounds.
- Condition:

  ```math
  \sum_{k=1}^{\infty}k\lvert g(k)\rvert<\infty.
  ```

- Related analysis: Theorem 2.1 and Simulation 06.

### Uniformly stable family

- Meaning: A collection of filters satisfying a common stability bound that
  does not depend on the family index.
- Related analysis: Stability assumptions used in ergodicity results.

### Monic filter

- Meaning: A noise filter whose zero-lag coefficient is one.
- Condition:

  ```math
  H(q)=\sum_{k=0}^{\infty}h(k)q^{-k},
  \qquad h(0)=1.
  ```

- Related equation: (2.31).

### Unit-circle stability view

- Meaning: For a causal rational discrete-time transfer function, stability
  places all poles strictly inside the unit circle in the $z$-plane.
- Condition: No pole lies on or outside the unit circle.
- Related analysis: Pole-zero plots and spectral factorization.

## 4. Fourier and finite-record concepts

### Finite Fourier transform

- Meaning: Represents a finite record using complex sinusoids.
- Notation:

  ```math
  U_N(\omega)=\frac{1}{\sqrt{N}}
  \sum_{t=1}^{N}u(t)e^{-\mathrm{i}\omega t}.
  ```

- Related equation: (2.37).

### DFT

- Meaning: The finite Fourier transform evaluated at the DFT frequencies.
- Notation: $\omega_k=2\pi k/N$.
- Related equations: (2.37)–(2.42).

### Inverse DFT

- Meaning: Reconstructs the finite record from its Fourier coefficients.
- Related equation: (2.38).
- Related analysis: DFT and Parseval simulation.

### Roots of unity

- Meaning: Complex numbers equally spaced on the unit circle.
- Identity:

  ```math
  \frac{1}{N}\sum_{k=1}^{N}e^{2\pi\mathrm{i}rk/N}=0,
  \qquad r=1,\ldots,N-1.
  ```

- Related equation: (2.39).

### Orthogonality

- Meaning: Different DFT basis sinusoids have zero inner product.
- Consequence: The roots-of-unity identity makes DFT reconstruction and
  Parseval's relation possible.

### Periodogram

- Meaning: The squared magnitude of the normalized finite Fourier transform.
- Notation:

  ```math
  I_N(\omega)=\lvert U_N(\omega)\rvert^2.
  ```

- Related equation: (2.43).

### Parseval's relation

- Meaning: Time-domain signal energy equals frequency-domain energy.
- Related equation: (2.44).
- Related analysis: Simulation 03.

### Boundary effect

- Meaning: The difference between filtering an infinite sequence and filtering
  only a finite record.
- Notation: $R_N(\omega)$ in Theorem 2.1.
- Related analysis: Simulation 06.

## 5. Statistical and spectral concepts

### Mean function

- Meaning: Expected value of a signal at time $t$.
- Notation: $m_s(t)=\mathbb{E}\{s(t)\}$.
- Related analysis: Quasi-stationarity.

### Covariance function

- Meaning: Second-order dependence between samples separated by lag $\tau$.
- Notation for a zero-mean stationary process:

  ```math
  R_s(\tau)=\mathbb{E}\{s(t)s(t-\tau)\}.
  ```

- Related equations: (2.14) and (2.61).

### Cross-covariance

- Meaning: Dependence between two signals at a relative lag.
- Notation:

  ```math
  R_{su}(\tau)=\mathbb{E}\{s(t)u(t-\tau)\}.
  ```

- Related equation: (2.62).

### Stationary process

- Meaning: A process whose statistical properties do not change with absolute
  time.
- Condition: The covariance depends only on the lag $\tau$.
- Related analysis: Section 2.3.

### Quasi-stationary signal

- Meaning: A broader signal class whose bounded time-averaged second-order
  quantities converge.
- Related equations: (2.58)–(2.61).
- Related analysis: Spectrum estimation.

### Time average

- Meaning: An average over a measured record.
- Notation: $N^{-1}\sum_{t=1}^{N}f(t)$.
- Related analysis: Ergodicity.

### Ensemble average

- Meaning: An expectation over possible realizations.
- Notation: $\mathbb{E}\{f(t)\}$.
- Related analysis: Stationarity and ergodicity.

### Spectrum

- Meaning: The Fourier transform of the covariance function.
- Notation:

  ```math
  \Phi_s(\omega)=\sum_{\tau=-\infty}^{\infty}
  R_s(\tau)e^{-\mathrm{i}\omega\tau}.
  ```

- Related equation: (2.63).

### Cross-spectrum

- Meaning: The Fourier transform of the cross-covariance.
- Notation:

  ```math
  \Phi_{su}(\omega)=\sum_{\tau=-\infty}^{\infty}
  R_{su}(\tau)e^{-\mathrm{i}\omega\tau}.
  ```

- Related equation: (2.64).

### Inverse spectral relation

- Meaning: Recovers covariance from the spectrum.
- Notation:

  ```math
  R_s(\tau)=\frac{1}{2\pi}\int_{-\pi}^{\pi}
  \Phi_s(\omega)e^{\mathrm{i}\omega\tau}\,d\omega.
  ```

- Related equation: (2.65).

### Spectral line

- Meaning: A Dirac-delta peak in the spectrum of a periodic or sinusoidal
  signal.
- Related equations: (2.67)–(2.69).

### Cospectrum

- Meaning: The real part of a cross-spectrum.
- Notation: $\operatorname{Re}\Phi_{su}(\omega)$.

### Quadrature spectrum

- Meaning: The imaginary part of a cross-spectrum.
- Notation: $\operatorname{Im}\Phi_{su}(\omega)$.

### Amplitude spectrum

- Meaning: The magnitude of a cross-spectrum.
- Notation: $\lvert\Phi_{su}(\omega)\rvert$.

### Phase spectrum

- Meaning: The phase of a cross-spectrum.
- Notation: $\arg\Phi_{su}(\omega)$.

### Second-order properties

- Meaning: Mean, covariance, and related spectral quantities.
- Important limitation: Spectra describe second-order behavior and do not in
  general determine the complete probability distribution.

## 6. Spectrum transformation and stochastic models

### Filtered-noise spectrum

- Meaning: The spectrum produced by filtering white noise.
- Notation:

  ```math
  \Phi_v(\omega)=\lambda\lvert H(e^{\mathrm{i}\omega})\rvert^2.
  ```

- Related equation: (2.70).
- Related analysis: Simulation 05.

### Spectrum transformation theorem

- Meaning: A stable filter multiplies the input spectrum by the squared
  magnitude of its frequency response.
- Theorem 2.2:

  ```math
  \Phi_s(\omega)=\lvert G(e^{\mathrm{i}\omega})\rvert^2\Phi_w(\omega).
  ```

- Related equations: (2.78)–(2.80).

### Cross-spectrum transformation

- Meaning: The filter also transforms the input-output cross-spectrum.
- Notation:

  ```math
  \Phi_{sw}(\omega)=G(e^{\mathrm{i}\omega})\Phi_w(\omega).
  ```

- Related equation: (2.80).

### Spectral factorization

- Meaning: Construction of a stable filter whose squared magnitude equals a
  given positive spectrum, up to a noise variance.
- Notation:

  ```math
  \Phi_v(\omega)=\lambda\lvert R(e^{\mathrm{i}\omega})\rvert^2.
  ```

- Related analysis: Spectral-factorization and ARMA simulation.

### AR model

- Meaning: A process explained by its own past plus white noise.
- Notation: $A(q)v(t)=e(t)$.
- Related equation: (2.86).

### MA model

- Meaning: A process formed by a finite moving average of white noise.
- Notation: $v(t)=C(q)e(t)$.
- Related equation: (2.87).

### ARMA model

- Meaning: A process combining autoregressive and moving-average parts.
- Notation: $A(q)v(t)=C(q)e(t)$.
- Related equations: (2.84)–(2.85).

## 7. Ergodicity and multivariable systems

### Ergodicity

- Meaning: Time averages from one realization converge to ensemble averages.
- Related equation: (2.89).
- Related analysis: Simulation 07.

### Almost-sure convergence

- Meaning: Convergence that occurs with probability one.
- Related result: Theorem 2.3.

### Multivariable system

- Meaning: A system with vector inputs, outputs, or disturbances.
- Notation:

  ```math
  y(t)=G(q)u(t)+H(q)e(t).
  ```

- Related analysis: Section 2.5.

### Transfer-function matrix

- Meaning: A matrix whose entries map individual inputs to individual
  outputs.
- Notation: $G(q)\in\mathbb{R}^{p\times m}$.
- Related equation: (2.90).

### Covariance matrix

- Meaning: A matrix of lagged second-order relationships between vector
  signals.
- Notation:

  ```math
  R_s(\tau)=\mathbb{E}\{s(t)s^{\mathsf T}(t-\tau)\}.
  ```

- Related equation: (2.92).

### Spectral-density matrix

- Meaning: The matrix Fourier transform of the covariance matrix.
- Notation:

  ```math
  \Phi_s(\omega)=G(e^{\mathrm{i}\omega})\Phi_u(\omega)
  G^{\mathsf T}(e^{-\mathrm{i}\omega}).
  ```

- Related equation: (2.94).
- Related analysis: Simulation 08.

### MIMO system

- Meaning: A multiple-input, multiple-output system.
- Notation: $G(q)$ is a matrix with several input-output channels.
- Related analysis: Multivariable spectra.

## 8. Glossary connection map

```mermaid
flowchart TD
    A["Impulse response<br/>g(k)"]
    B["Transfer operator<br/>G(q), H(q)"]
    C["Stability<br/>monic filters"]
    D["Frequency response<br/>gain and phase"]
    E["DFT<br/>periodogram"]
    F["Covariance<br/>quasi-stationarity"]
    G["Spectrum<br/>cross-spectrum"]
    H["Filtering theorem<br/>spectral transformation"]
    I["Spectral factorization<br/>ARMA"]
    J["Ergodicity<br/>one realization"]
    K["Multivariable<br/>matrix spectra"]

    A --> B
    B --> C
    B --> D
    D --> E
    F --> G
    B --> H
    G --> H
    H --> I
    E --> J
    G --> J
    H --> K
```

## 9. Priority terms for study

The highest-priority terms for Chapter 2 assignments are:

1. impulse response;
2. shift operator;
3. transfer function;
4. stable and strictly stable;
5. monic;
6. frequency response;
7. DFT and periodogram;
8. Parseval's relation;
9. covariance and spectrum;
10. quasi-stationarity;
11. filtered white noise;
12. Theorem 2.2;
13. spectral factorization;
14. ARMA;
15. ergodicity.

## 10. Repository links

- [Chapter 2 README](README.md)
- [Chapter 2 equation map](equation-map.md)
- [Chapter 2 concept map](concept-map.md)
- [Chapter 2 simulations](simulations/)
