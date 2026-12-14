# Chapter 4 Equation Map

This map collects the equations that organize Chapter 4 of Ljung (1999). The
notation follows the book: $q$ is the forward shift operator, polynomials are
written in powers of $q^{-1}$, and $\theta$ denotes the parameter vector.

## 1. Models and predictor models

| Equations | Main result | Role |
|---|---|---|
| (4.1)–(4.3) | $y=G(q)u+H(q)e$ and disturbance moments | Complete linear model |
| (4.4)–(4.5) | $y=G(q,\theta)u+H(q,\theta)e$ | Parameterized model set |
| (4.6) | $\widehat y=H^{-1}Gu+[1-H^{-1}]y$ | One-step predictor |

## 2. Transfer-function model families

| Equations | Main result | Model or idea |
|---|---|---|
| (4.7)–(4.13) | $A(q)y=B(q)u+e$ and $\widehat y=\varphi^{\mathsf T}\theta$ | ARX and linear regression |
| (4.14)–(4.21) | $A(q)y=B(q)u+C(q)e$ | ARMAX and pseudolinear regression |
| (4.22)–(4.23) | $A(q)y=B(q)u+D(q)^{-1}e$ and $A(q)y=B(q)u+C(q)D(q)^{-1}e$ | ARARX and ARARMAX extensions |
| (4.24)–(4.30) | $y=F(q)^{-1}B(q)u+e$ | Output-error model |
| (4.31)–(4.32) | Independent rational descriptions of $G$ and $H$ | Box–Jenkins model |
| (4.33)–(4.45) | $G=B/(AF)$ and $H=C/(AD)$ | General black-box family |
| (4.46)–(4.48) | $G_c(p,\theta)$ | Continuous-time black-box models |
| (4.49)–(4.58) | Matrix-polynomial descriptions | Multivariable models |

For the general family,

~~~math
G(q,\theta)=\frac{B(q,\theta)}{A(q,\theta)F(q,\theta)},
\qquad
H(q,\theta)=\frac{C(q,\theta)}{A(q,\theta)D(q,\theta)}.
~~~

The predictor filters are

~~~math
W_u(q,\theta)=H^{-1}(q,\theta)G(q,\theta)
=\frac{D(q,\theta)B(q,\theta)}{C(q,\theta)F(q,\theta)},
~~~

~~~math
W_y(q,\theta)=1-H^{-1}(q,\theta)
=1-\frac{A(q,\theta)D(q,\theta)}{C(q,\theta)}.
~~~

## 3. State-space models

| Equations | Main result | Role |
|---|---|---|
| (4.59)–(4.62) | $\dot x=F x+G u$, $y=H x+v$ | Physical continuous-time model |
| (4.63)–(4.69) | $A_d=e^{FT}$ and $B_d=\int_0^T e^{F\tau}G\,d\tau$ | Exact zero-order-hold sampling |
| (4.70)–(4.76) | DC-servomotor state-space model | Physical example |
| (4.77)–(4.80) | $x^+=Ax+Bu$, $y=Cx+v$ | Discrete state-space model |
| (4.81)–(4.86) | Process/measurement noise and Riccati equation | Kalman predictor |
| (4.87)–(4.89) | $x^+=Ax+Bu+Ke$, $y=Cx+e$ | Innovations representation |
| (4.90)–(4.92) | Time-varying $P(t)$ and $K(t)$ | Finite-record initialization |
| (4.93)–(4.96) | Continuous process noise sampling | Sampled process-noise covariance |

The exact zero-order-hold formulas are

~~~math
A_d(\theta)=e^{F(\theta)T},
\qquad
B_d(\theta)=\int_0^T e^{F(\theta)\tau}G(\theta)\,d\tau.
~~~

The innovations form is

~~~math
x(t+1)=A(\theta)x(t)+B(\theta)u(t)+K(\theta)e(t),
~~~

~~~math
y(t)=C(\theta)x(t)+e(t).
~~~

## 4. Distributed-parameter model

| Equations | Main result | Role |
|---|---|---|
| (4.97)–(4.100) | Heat-diffusion PDE and boundary conditions | Heated rod |
| (4.102)–(4.105) | Laplace-domain solution $G_c(s,\theta)$ | Infinite-dimensional transfer function |

## 5. Formal model structures

| Equations | Main result | Role |
|---|---|---|
| (4.106)–(4.112) | $T=[G\ H]$ and $W=[H^{-1}G\ 1-H^{-1}]$ | Transfer-function/predictor correspondence |
| (4.113)–(4.117) | Model equality and model sets | Formal model definitions |
| (4.118)–(4.122) | Predictor gradient $\Psi$ and transfer gradient $T'$ | Differentiable model structures |
| (4.123)–(4.128) | Stability domain and local/global identifiability | Structural conditions |
| (4.129)–(4.145) | Identifiability of SISO structures | ARX, OE, general polynomial, and state-space results |

The predictor gradient is the key object for the local-identifiability
experiment:

~~~math
\Psi(z,\theta)=\frac{\partial W(z,\theta)}{\partial\theta}.
~~~

The numerical Gram matrix used in Problem 4G.4 is

~~~math
\Gamma_1(\theta)
=\frac{1}{2\pi}\int_{-\pi}^{\pi}
\Psi(e^{\mathrm{i}\omega},\theta)
\Psi^*(e^{\mathrm{i}\omega},\theta)\,d\omega.
~~~

## 6. Appendix 4A

| Equations | Main result | Role |
|---|---|---|
| (4A.1)–(4A.15) | MFDs and left coprimeness | MIMO identifiability |
| (4A.16)–(4A.26) | Canonical state-space structures | Multiindex parameterization |
| (4A.27)–(4A.33) | Block Hankel rank and overlapping structures | Realization and model sets |
| (4A.34) onward | Proofs of the Hankel lemmas | Technical details |

## Simulation links

- [Model structures and predictors](simulations/01-model-structures-and-predictors/README.md)
- [Physical state-space sampling](simulations/02-physical-state-space-sampling/README.md)
- [Innovations and Kalman filter](simulations/03-innovations-and-kalman-filter/README.md)
- [Identifiability](simulations/04-identifiability/README.md)
- [Multivariable model structures](simulations/05-multivariable-model-structures/README.md)
