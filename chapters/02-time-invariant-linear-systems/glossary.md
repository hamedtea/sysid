# Chapter 2 Glossary Map

This glossary follows Chapter 2 of Lennart Ljung's *System Identification:
Theory for the User*, 2nd edition, 1999.

Each entry gives:

- the meaning of the concept;
- the notation used in the chapter;
- the principal equation references;
- the related simulation or analysis.

The equation details are collected in
[equation-map.md](equation-map.md), and the logical dependencies are shown in
[concept-map.md](concept-map.md).

## 1. System concepts

| Term | Meaning | Notation or equation | Related analysis |
|---|---|---|---|
| Linear system | A system satisfying superposition: the response to $a u_1+b u_2$ is $a y_1+b y_2$. | Linear combination of inputs gives the same linear combination of outputs. | Impulse response |
| Time-invariant system | A time shift in the input produces the same time shift in the output. | $u(t) \mapsto y(t)$ implies $u(t-t_0) \mapsto y(t-t_0)$. | Transfer functions |
| Causal system | The output at time $t$ depends only on present and past inputs. | $g(\tau)=0$ for $\tau<0$. | Impulse response |
| Impulse response | The output produced by an impulse; it completely characterizes a causal LTI system. | $g(\tau)$ in continuous time, $g(k)$ in discrete time. | Equations (2.1) and (2.6) |
| Sampling interval | The time between two consecutive measurements. | $t_k=kT$. | Equations (2.2)-(2.5) |
| Zero-order hold | The input is constant between two sampling instants. | $u(t)=u_k$ for $kT\le t<(k+1)T$. | Simulation 01 |
| Sampled impulse response | The impulse response after sampling a continuous-time system. | $g_T(\ell)=\int_{(\ell-1)T}^{\ell T}g(\tau)d\tau$. | Equations (2.4)-(2.5) |
| Disturbance | An unknown effect added to the system output, such as measurement noise or an uncontrolled input. | $y(t)=G(q)u(t)+v(t)$. | Disturbance block |
| White noise | A sequence of independent random variables, usually with zero mean and variance $\lambda$. | $\mathbb{E}[e(t)e(t-\tau)]=\lambda\delta_{\tau}$. | Filtered-noise simulation |
| Filtered white noise | A disturbance obtained by passing white noise through a linear filter. | $v(t)=H(q)e(t)$. | Equation (2.9), Simulation 05 |
| Stochastic process | A time-indexed collection of random variables. | $\{e(t)\}$ or $\{v(t)\}$. | Spectrum |
| Realization | One observed numerical sequence produced by a stochastic process. | A measured record $s(1),\ldots,s(N)$. | Ergodicity |

## 2. Operators and transfer functions

| Term | Meaning | Notation or equation | Related analysis |
|---|---|---|---|
| Forward shift | Moves a sequence one step forward. | $q u(t)=u(t+1)$. | Equation (2.15) |
| Backward shift | Delays a sequence by one sample. | $q^{-1}u(t)=u(t-1)$. | Equation (2.15) |
| Transfer operator | An operator formed from the impulse-response coefficients. | $G(q)=\sum_{k=1}^{\infty}g(k)q^{-k}$. | Equations (2.15)-(2.16) |
| Transfer function | The complex-variable representation of the transfer operator. | $G(z)=\sum_{k=1}^{\infty}g(k)z^{-k}$. | Equation (2.17) |
| Noise transfer function | The filter that shapes white noise into a disturbance. | $H(q)=\sum_{k=0}^{\infty}h(k)q^{-k}$. | Equations (2.18)-(2.20) |
| Basic system model | The input-output dynamics plus additive disturbance. | $y(t)=G(q)u(t)+H(q)e(t)$. | Equation (2.20), summary (2.97) |
| Frequency function | The transfer function evaluated on the unit circle. | $G(e^{\mathrm{i}\omega})$. | Equations (2.34)-(2.36) |
| Frequency response | The complex response of the system at frequency $\omega$. | $G(e^{\mathrm{i}\omega})$. | Sinusoidal simulation |
| Gain | The amplitude multiplication applied to a sinusoid. | $\lvert G(e^{\mathrm{i}\omega})\rvert$. | Equation (2.33) |
| Phase shift | The phase displacement applied to a sinusoid. | $\arg G(e^{\mathrm{i}\omega})$. | Equation (2.34) |
| Pole | A value of $z$ where a rational transfer function becomes unbounded. | Usually a zero of the denominator polynomial. | Stability |
| Zero | A value of $z$ where the transfer function is zero. | $G(z)=0$. | Frequency response |

## 3. Stability and normalization

| Term | Meaning | Mathematical condition | Related analysis |
|---|---|---|---|
| Stable filter | A filter with an absolutely summable impulse response. | $\sum_{k=1}^{\infty}\lvert g(k)\rvert<\infty$. | BIBO stability |
| BIBO stability | Every bounded input produces a bounded output. | Guaranteed by absolute summability of $g(k)$. | Theorem 2.2 |
| Strictly stable filter | A stronger stability condition used for finite-record bounds. | $\sum_{k=1}^{\infty}k\lvert|g(k)\rvert|<\infty$. | Theorem 2.1 |
| Uniformly stable family | A collection of filters satisfying a common stability bound. | The bound is independent of the family index. | Theorem 2.3 |
| Monic filter | A filter whose zero-lag coefficient is one. | If $H(q)=\sum_{k=0}^{\infty}h(k)q^{-k}$, then $h(0)=1$. | Equation (2.31) |
| Unit-circle stability view | For rational discrete-time transfer functions, stability places poles inside the unit circle in the $z$-plane. | No poles on or outside the unit circle. | Poles and spectra |

## 4. Fourier and finite-record concepts

| Term | Meaning | Notation or equation | Related analysis |
|---|---|---|---|
| Finite Fourier transform | Represents a finite record using complex sinusoids. | $U_N(\omega)=\frac{1}{\sqrt N}\sum_{t=1}^{N}u(t)e^{-\mathrm{i}\omega t}$. | Equation (2.37) |
| DFT | The finite Fourier transform evaluated at the DFT frequencies. | $\omega_k=2\pi k/N$. | Equations (2.37)-(2.42) |
| Inverse DFT | Reconstructs the finite record from its Fourier coefficients. | Inverse relation (2.38). | DFT simulation |
| Roots of unity | Complex numbers equally spaced on the unit circle. | $\frac1N\sum_{k=1}^{N}e^{2\pi\mathrm{i}rk/N}=0$ for $r=1,\ldots,N-1$. | Equation (2.39) |
| Orthogonality | Different DFT basis sinusoids have zero inner product. | Consequence of the roots-of-unity identity. | DFT and Parseval |
| Periodogram | The squared magnitude of the finite Fourier transform, normalized by record length. | $I_N(\omega)=\frac1N\lvert|U_N(\omega)\rvert|^2$. | Equation (2.43) |
| Parseval's relation | Time-domain signal energy equals frequency-domain energy. | Equation (2.44). | Simulation 03 |
| Boundary effect | The difference between filtering an infinite sequence and filtering a finite record. | $R_N(\omega)$ in Theorem 2.1. | Simulation 06 |

## 5. Statistical and spectral concepts

| Term | Meaning | Notation or equation | Related analysis |
|---|---|---|---|
| Mean function | Expected value of a signal at time $t$. | $m_s(t)=\mathbb{E}[s(t)]$. | Quasi-stationarity |
| Covariance function | Second-order dependence between samples separated by lag $\tau$. | $R_s(\tau)=\mathbb{E}[s(t)s(t-\tau)]$ for a zero-mean stationary process. | Equation (2.14), (2.61) |
| Cross-covariance | Dependence between two signals at a relative lag. | $R_{su}(\tau)=\mathbb{E}[s(t)u(t-\tau)]$. | Equation (2.62) |
| Stationary process | A process whose statistical properties do not change with absolute time. | Covariance depends only on $\tau$. | Section 2.3 |
| Quasi-stationary signal | A broader signal class whose bounded time-averaged second-order quantities converge. | Definition (2.58)-(2.61). | Spectrum estimation |
| Time average | An average over a measured record. | $\frac1N\sum_{t=1}^{N}f(t)$. | Ergodicity |
| Ensemble average | An expectation over possible realizations. | $\mathbb{E}[f(t)]$. | Stationarity |
| Spectrum | Fourier transform of the covariance function. | $\Phi_s(\omega)=\sum_{\tau=-\infty}^{\infty}R_s(\tau)e^{-\mathrm{i}\omega\tau}$. | Equation (2.63) |
| Cross-spectrum | Fourier transform of the cross-covariance. | $\Phi_{su}(\omega)=\sum_{\tau}R_{su}(\tau)e^{-\mathrm{i}\omega\tau}$. | Equation (2.64) |
| Inverse spectral relation | Recovers covariance from the spectrum. | $R_s(\tau)=\frac{1}{2\pi}\int_{-\pi}^{\pi}\Phi_s(\omega)e^{\mathrm{i}\omega\tau}d\omega$. | Equation (2.65) |
| Spectral line | A Dirac-delta peak in the spectrum of a periodic or sinusoidal signal. | Peaks at harmonic frequencies. | Equations (2.67)-(2.69) |
| Cospectrum | The real part of a cross-spectrum. | $\mathrm{Re}\Phi_{su}(\omega)$. | Cross-spectral analysis |
| Quadrature spectrum | The imaginary part of a cross-spectrum. | $\mathrm{Im}\Phi_{su}(\omega)$. | Cross-spectral analysis |
| Amplitude spectrum | The magnitude of a cross-spectrum. | $\lvert|\Phi_{su}(\omega)\rvert|$. | Cross-spectral analysis |
| Phase spectrum | The phase of a cross-spectrum. | $\arg\Phi_{su}(\omega)$. | Cross-spectral analysis |
| Second-order properties | Mean, covariance, and related spectral quantities. | Spectra do not determine the full probability distribution. | Section 2.3 |

## 6. Spectrum transformation and stochastic models

| Term | Meaning | Notation or equation | Related analysis |
|---|---|---|---|
| Filtered-noise spectrum | The spectrum produced by filtering white noise. | $\Phi_v(\omega)=\lambda\lvert|H(e^{\mathrm{i}\omega})\rvert^2$. | Equation (2.70), Simulation 05 |
| Spectrum transformation theorem | A stable filter multiplies the input spectrum by its squared frequency-response magnitude. | $\Phi_s(\omega)=\lvertG(e^{\mathrm{i}\omega})\rvert|^2\Phi_w(\omega)$. | Theorem 2.2 |
| Cross-spectrum transformation | The filter also transforms the cross-spectrum. | $\Phi_{sw}(\omega)=G(e^{\mathrm{i}\omega})\Phi_w(\omega)$. | Equation (2.80) |
| Spectral factorization | Construction of a stable filter whose squared magnitude equals a given positive spectrum, up to noise variance. | $\Phi_v(\omega)=\lambda\lvert|R(e^{\mathrm{i}\omega})\rvert|^2$. | Section 2.3 |
| AR model | A process explained by its own past plus white noise. | $A(q)v(t)=e(t)$. | Equation (2.86) |
| MA model | A process formed by a finite moving average of white noise. | $v(t)=C(q)e(t)$. | Equation (2.87) |
| ARMA model | A process combining autoregressive and moving-average parts. | $A(q)v(t)=C(q)e(t)$. | Equations (2.84)-(2.85) |

## 7. Ergodicity and multivariable systems

| Term | Meaning | Notation or equation | Related analysis |
|---|---|---|---|
| Ergodicity | Time averages from one realization converge to ensemble averages. | Equation (2.89). | Simulation 07 |
| Almost-sure convergence | Convergence that occurs with probability one. | Used in Theorem 2.3. | Ergodicity |
| Multivariable system | A system with vector inputs, outputs, or disturbances. | $y(t)=G(q)u(t)+H(q)e(t)$. | Section 2.5 |
| Transfer-function matrix | A matrix whose entries map individual inputs to individual outputs. | $G(q)\in\mathbb{R}^{p\times m}$. | Equation (2.90) |
| Covariance matrix | Matrix of lagged second-order relationships between vector signals. | $R_s(\tau)=\mathbb{E}[s(t)s^T(t-\tau)]$. | Equation (2.92) |
| Spectral-density matrix | Matrix Fourier transform of the covariance matrix. | $\Phi_s(\omega)=G(e^{\mathrm{i}\omega})\Phi_u(\omega)G^T(e^{-\mathrm{i}\omega})$. | Equation (2.94), Simulation 08 |
| MIMO system | Multiple-input, multiple-output system. | $G(q)$ is a matrix with several input-output channels. | Multivariable spectra |

## 8. Glossary connection map

```mermaid
---
config:
  flowchart:
    htmlLabels: true
    wrappingWidth: 220
    minNodeWidth: 220
    padding: 18
    nodeSpacing: 35
    rankSpacing: 55
---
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
