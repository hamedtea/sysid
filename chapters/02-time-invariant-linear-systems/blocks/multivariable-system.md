# Multivariable System

This block extends the scalar Chapter 2 model to systems with several inputs
and outputs. The main changes are vector and matrix dimensions, transposes,
and the fact that matrix multiplication does not generally commute.

## 1. Vector input-output model

Let $u(t)\in\mathbb{R}^{m}$ be the input vector, $y(t)\in\mathbb{R}^{p}$ the
output vector, and $e(t)\in\mathbb{R}^{p}$ a disturbance vector. The basic
multivariable model is

$$
y(t)=G(q)u(t)+H(q)e(t),
\qquad\text{(2.90)}
$$

where

$$
G(q)\in\mathbb{R}^{p\times m},\qquad
H(q)\in\mathbb{R}^{p\times p}.
$$

The entry $G_{ij}(q)$ is the transfer function from input $j$ to output $i$.
The matrix $H(q)$ mixes the innovation components and produces the
output-disturbance components.

The innovation covariance is now a matrix:

$$
E[e(t)e(t)^{T}]=Λ.
$$

## 2. Impulse responses and stability

Write

$$
G(q)=\sum_{k=1}^{\infty}g(k)q^{-k},\qquad
H(q)=\sum_{k=0}^{\infty}h(k)q^{-k},
$$

where $g(k)$ is $p\times m$ and $h(k)$ is $p\times p$. Ljung uses the
Frobenius norm

$$
\lVert A\rVert_F
=\left(\sum_{i,j}|A_{ij}|^2\right)^{1/2}
\qquad\text{(2.91)}
$$

and defines stability by

$$
\sum_{k=1}^{\infty}\lVert g(k)\rVert_F<\infty.
$$

The same condition applies to $H$ with its impulse-response matrices.

## 3. Matrix covariances and spectra

For a vector signal $s(t)$, the covariance matrix at lag $r$ is

$$
R_s(r)=E\left[s(t)s(t-r)^{T}\right].
\qquad\text{(2.92)}
$$

For two vector signals $s(t)$ and $w(t)$, define the cross-covariance

$$
R_{sw}(r)=E\left[s(t)w(t-r)^{T}\right].
\qquad\text{(2.93)}
$$

Their spectra are matrix Fourier transforms. The transpose at negative
frequency is required to preserve matrix dimensions and conjugate symmetry.

## 4. Multivariable filtering theorem

If $s(t)=G(q)w(t)$, Theorem 2.2 becomes

$$
Φ_s(ω)
=G(e^{iω})Φ_w(ω)G^{T}(e^{-iω}).
\qquad\text{(2.94)}
$$

For the disturbed model, the corresponding output spectrum is

$$
Φ_y(ω)
=G(e^{iω})Φ_u(ω)G^{T}(e^{-iω})
 +H(e^{iω})ΛH^{T}(e^{-iω}),
\qquad\text{(2.96)}
$$

when the input and innovation are uncorrelated. If they are correlated, the
cross-spectrum terms must also be included; equation (2.95) displays this
general expansion.

For real-valued systems, the transpose at $e^{-iω}$ is equivalent to the
conjugate transpose of the frequency-response matrix at $e^{iω}$:

$$
G^{T}(e^{-iω})=G^{*}(e^{iω}).
$$

Consequently, $Φ_y(ω)$ is Hermitian and positive semidefinite.

## 5. Conceptual block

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
flowchart LR
    U["Vector input u(t)"] --> G["Matrix G(q)"]
    E["Vector innovation e(t)"] --> H["Matrix H(q)"]
    G --> S["Vector sum"]
    H --> S
    S --> Y["Vector output y(t)"]
```

Each input-output channel is represented by one entry of $G(q)$, while the
disturbance channels are represented by $H(q)$.

## 6. Repository connections

- 08-mimo-spectra: simulates a two-input, two-output system and checks matrix
  spectra.
- 05-filtered-white-noise: provides the scalar special case of the disturbance
  path.
- frequency-domain-model.md: supplies the scalar filtering theorem used
  entrywise and then lifted to matrices.
- equation-map.md: records equations (2.90)--(2.96).

## References in Ljung (1999)

Section 2.5, equations (2.90)--(2.96), together with Theorem 2.2 and its
matrix-valued counterpart.
