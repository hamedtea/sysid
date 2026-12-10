# Basic System

This block introduces the deterministic, discrete-time linear time-invariant
(LTI) system used throughout Chapter 2 of Ljung (1999). The central idea is
that a complete LTI input-output description is given by its impulse response.

## 1. Input-output relation

For a continuous-time system with impulse response $g(τ)$, the output is the
convolution

$$
y(t)=\int_{0}^{\infty}g(τ)u(t-τ)\thinspace dτ.
$$

If the input is sampled and represented by the discrete sequence $u(t)$, the
corresponding discrete-time relation is

$$
y(t)=\sum_{k=1}^{\infty}g(k)u(t-k),\qquad t=0,1,2,\ldots
\qquad\text{(2.6)}
$$

The index starts at $k=1$ in the input-output model because the sampled
impulse response is defined with the appropriate sampling delay. A different
choice of indexing is possible, but it must be used consistently.

## 2. Sampling and zero-order hold

Let the sampling interval be $T$. Under a zero-order hold, the continuous
input is constant on each sampling interval:

$$
u(t)=u(kT),\qquad kT\le t<(k+1)T.
\qquad\text{(2.3)}
$$

The exact sampled impulse-response coefficients are

$$
g_T(ℓ)=\int_{(ℓ-1)T}^{ℓ T}g(τ)\thinspace dτ,
\qquad ℓ=1,2,\ldots
\qquad\text{(2.5)}
$$

and the sampled output is obtained by convolution with $g_T(ℓ)$. Thus,
zero-order-hold sampling is exact for a piecewise-constant input; it is not
an approximation to that input assumption.

## 3. Shift operator and transfer function

The forward shift operator is defined by

$$
qu(t)=u(t+1),
$$

so the backward shift satisfies

$$
q^{-k}u(t)=u(t-k).
$$

Using this notation, define the transfer operator

$$
G(q)=\sum_{k=1}^{\infty}g(k)q^{-k}.
\qquad\text{(2.16)}
$$

Then the convolution relation becomes

$$
y(t)=G(q)u(t).
\qquad\text{(2.15)}
$$

The associated complex transfer function is

$$
G(z)=\sum_{k=1}^{\infty}g(k)z^{-k}.
\qquad\text{(2.17)}
$$

The notation $G(q)$ describes an operator acting on a sequence, while
$G(z)$ is a complex-valued function. On the unit circle, $z=e^{iω}$, the
function $G(e^{iω})$ gives the frequency response.

## 4. Stability

The filter is stable when its impulse response is absolutely summable:

$$
\sum_{k=1}^{\infty}|g(k)|<\infty.
\qquad\text{(2.27)}
$$

This is the discrete-time BIBO condition: every bounded input produces a
bounded output. Ljung also uses strict stability when

$$
\sum_{k=1}^{\infty}k|g(k)|<\infty.
\qquad\text{(2.30)}
$$

For rational transfer functions, stability implies strict stability. In the
$z$-plane, stability means that the Laurent expansion is valid outside the
unit circle and that the transfer function has no poles on or outside the
unit circle under this convention.

## 5. Conceptual block

```mermaid
flowchart LR
    U["Input u(t)"] --> G["Impulse response g(k)<br/>or transfer G(q)"]
    G --> Y["Output y(t)"]
```

The deterministic block is the foundation for the disturbance, frequency
domain, and multivariable descriptions.

## 6. Repository connections

- 01-impulse-response-sampling: computes and verifies $g_T(ℓ)$.
- 02-sinusoidal-response: tests the gain and phase of $G(e^{iω})$.
- 06-finite-record-filtering: compares finite-record filtering with the
  ideal convolution.
- equation-map.md: follows the transition from (2.1)--(2.6) to
  (2.15)--(2.17) and the stability conditions.

## References in Ljung (1999)

Section 2.1, equations (2.1)--(2.6), (2.15)--(2.17), and (2.27)--(2.31).

