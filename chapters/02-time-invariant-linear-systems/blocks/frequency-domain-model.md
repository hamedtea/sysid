# Frequency-Domain Model

This block explains how an LTI system is described by frequency response,
finite Fourier transforms, periodograms, and spectra. It connects the
time-domain convolution model to quantities that can be estimated from data.

## 1. Sinusoidal response

For the input

$$
u(t)=\cos(ωt)=\mathrm{Re}\thinspace e^{iωt},
\qquad\text{(2.32)}
$$

the stable LTI system has the steady-state response

$$
y(t)=\mathrm{Re}\left[G(e^{iω})e^{iωt}\right].
\qquad\text{(2.33)}
$$

Writing

$$
G(e^{iω})=\left|G(e^{iω})\right|e^{i\varphi(ω)}
$$

shows that the system changes the sinusoid's amplitude by
$\left|G(e^{iω})\right|$ and its phase by $\varphi(ω)$. This is the
frequency-response interpretation of the transfer function.

## 2. Finite Fourier transform and DFT

For a finite record $s(1),\ldots,s(N)$, define the finite Fourier transform

$$
S_N(ω)=\sum_{t=1}^{N}s(t)e^{-iωt}.
\qquad\text{(2.37)}
$$

At the Fourier frequencies

$$
ω_k=\frac{2πk}{N},\qquad k=0,\ldots,N-1,
$$

the values $S_N(ω_k)$ form the discrete Fourier transform (DFT). The inverse
DFT reconstructs the record:

$$
s(t)=\frac{1}{N}\sum_{k=0}^{N-1}S_N(ω_k)e^{iω_k t}.
\qquad\text{(2.40)}
$$

The roots-of-unity identity can be written without a multiline case
environment:

$$
\sum_{t=1}^{N}e^{i(ω_k-ω_ℓ)t}
=N\ \text{if }k=ℓ,
\qquad
\sum_{t=1}^{N}e^{i(ω_k-ω_ℓ)t}
=0\ \text{if }k\neℓ.
$$

is the orthogonality relation behind the inverse DFT.

## 3. Periodogram and Parseval identity

The periodogram of a finite record is

$$
Φ_N(ω)=\frac{1}{N}\left|S_N(ω)\right|^2.
\qquad\text{(2.43)}
$$

Parseval's identity states that the total time-domain energy equals the total
DFT-domain energy:

$$
\sum_{t=1}^{N}|s(t)|^2
=\frac{1}{N}\sum_{k=0}^{N-1}|S_N(ω_k)|^2.
\qquad\text{(2.44)}
$$

This identity is an essential implementation check: a correct DFT and inverse
DFT must satisfy it up to numerical round-off.

## 4. Spectrum and cross-spectrum

For a quasi-stationary stochastic process with covariance

$$
R_s(r)=E[s(t)s(t-r)],
\qquad\text{(2.59)}
$$

the spectrum is the Fourier transform

$$
Φ_s(ω)=\sum_{r=-\infty}^{\infty}R_s(r)e^{-iωr}.
\qquad\text{(2.63)}
$$

For two processes, the cross-spectrum is obtained from the cross-covariance in
the same way. These definitions explain why the periodogram is a natural
finite-record estimate of spectral content.

## 5. Filtering theorem

If

$$
s(t)=G(q)w(t),
\qquad\text{(2.78)}
$$

and $G$ is stable, Theorem 2.2 gives

$$
Φ_s(ω)=G(e^{iω})Φ_w(ω)G(e^{-iω}).
\qquad\text{(2.79)}
$$

For real scalar signals, this becomes

$$
Φ_s(ω)=\left|G(e^{iω})\right|^2Φ_w(ω).
$$

The corresponding cross-spectrum relation is

$$
Φ_{sw}(ω)=G(e^{iω})Φ_w(ω).
\qquad\text{(2.80)}
$$

Applying the result to

$$
y(t)=G(q)u(t)+H(q)e(t),
\qquad\text{(2.81)}
$$

gives, when the input and disturbance are uncorrelated,

$$
Φ_y(ω)=\left|G(e^{iω})\right|^2Φ_u(ω)
       +λ\left|H(e^{iω})\right|^2.
\qquad\text{(2.82)}
$$

The corresponding input-output cross-spectrum is

$$
Φ_{yu}(ω)=G(e^{iω})Φ_u(ω),
\qquad\text{(2.83)}
$$

when the disturbance is uncorrelated with the input.

## 6. Conceptual block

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
    T["Time-domain record"] --> F["Finite Fourier transform"]
    F --> P["Periodogram"]
    F --> Q["Parseval check"]
    P --> S["Estimated spectrum"]
    S --> R["Filtering theorem"]
```

The frequency-domain path does not replace the time-domain model; it provides
an equivalent representation useful for analysis and identification.

## 7. Repository connections

- 02-sinusoidal-response: compares measured gain and phase with
  $G(e^{iω})$.
- 03-dft-and-parseval: verifies the DFT, inverse DFT, and (2.44).
- 04-periodogram: examines finite-record spectral estimates.
- 05-filtered-white-noise: checks $Φ_v=λ|H|^2$.
- 06-finite-record-filtering: illustrates boundary effects in finite data.

## References in Ljung (1999)

Section 2.2, equations (2.32)--(2.56); Section 2.3, equations (2.58)--(2.87);
Appendix 2A for the proof of Theorem 2.2.
