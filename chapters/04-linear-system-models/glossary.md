# Chapter 4 Glossary

This glossary follows Chapter 4 of Lennart Ljung's *System Identification:
Theory for the User*, 2nd edition, 1999.

## 1. Model and model-set concepts

| Term | Meaning | Notation or equation | Chapter reference |
|---|---|---|---|
| Model | A description of selected properties of a dynamical system for a stated purpose. | $y(t)=G(q)u(t)+H(q)e(t)$. | (4.1) |
| Complete probabilistic model | A model that specifies $G$, $H$, and the probability law of the innovation. | $(G,H,f_e)$. | (4.1)–(4.3) |
| Predictor model | A stable predictor filter without requiring a complete probability-density specification. | $\widehat y=W_u(q)u+W_y(q)y$. | Definition 4.1 |
| Model set | A collection of candidate models. | $\mathcal M^*=\{W(q,\theta):\theta\in D_\theta\}$. | (4.115) |
| Model structure | A differentiable parameterization of a model set. | $\mathcal M:D_\theta\to\mathcal M^*$. | Definition 4.3 |
| Model equality | Two models are equal when their predictor filters agree almost everywhere on the unit circle. | $W_1(e^{\mathrm{i}\omega})=W_2(e^{\mathrm{i}\omega})$. | (4.113) |
| Model containment | One structure is obtained by restricting another structure to a smaller parameter domain. | $\mathcal M_1\subset\mathcal M_2$. | (4.124) |
| Independently parameterized models | The transfer and noise models use separate parameter blocks. | $\theta=[\theta_G^{\mathsf T},\theta_H^{\mathsf T}]^{\mathsf T}$. | (4.125) |

## 2. Transfer-function structures

| Term | Meaning | Notation or equation | Chapter reference |
|---|---|---|---|
| ARX | Autoregressive model with an exogenous input. | $A(q)y(t)=B(q)u(t)+e(t)$. | (4.7)–(4.13) |
| Linear regression | A predictor that is a scalar product of a known regressor and parameter vector. | $\widehat y(t\mid\theta)=\varphi^{\mathsf T}(t)\theta$. | (4.10)–(4.12) |
| ARMAX | ARX model with a moving-average noise polynomial. | $A(q)y=B(q)u+C(q)e$. | (4.14)–(4.21) |
| Pseudolinear regression | A regression whose regressor contains prediction errors and therefore depends nonlinearly on the parameters. | $\widehat y(t\mid\theta)=\varphi^{\mathsf T}(t,\theta)\theta$. | (4.18)–(4.21) |
| ARARX | ARX model with an autoregressive equation-error filter. | $A(q)y=B(q)u+D(q)^{-1}e(t)$. | (4.22) |
| ARARMAX | General equation-error family with both autoregressive and moving-average noise factors. | $A(q)y=B(q)u+C(q)D(q)^{-1}e(t)$. | (4.23) |
| OE | Output-error model with independently parameterized plant and white measurement error. | $G(q)=B(q)/F(q)$ and $H(q)=1$. | (4.24)–(4.30) |
| Box–Jenkins model | A model with independently parameterized plant and noise transfer functions. | $G(q)=B(q)/F(q)$ and $H(q)=C(q)/D(q)$. | (4.31)–(4.32) |
| General black-box family | A common polynomial family containing the main SISO structures. | $G=B/(AF)$ and $H=C/(AD)$. | (4.33)–(4.45) |
| Delay | Number of samples between an input change and its first output effect. | $B(q)=q^{-n_k}\widetilde B(q)$. | (4.34) |

## 3. Predictor concepts

| Term | Meaning | Notation or equation | Chapter reference |
|---|---|---|---|
| Predictor filter | The pair of filters mapping input and measured output to a predicted output. | $W_u=H^{-1}G$, $W_y=1-H^{-1}$. | (4.6), (4.35) |
| Stable predictor | A predictor whose filters have absolutely summable impulse responses. | $W_u$ and $W_y$ are stable. | Definition 4.1 |
| Equation-error predictor | Predictor obtained directly from an equation-error model. | $\widehat y=B(q)u+[1-A(q)]y$. | (4.10) |
| Initial-condition effect | Error caused by starting a recursive predictor without the unavailable pre-record history. | Decays according to the poles of the predictor recursion. | (4.18) |
| Simulation model | A model whose predictor does not use measured output feedback. | $W_y(q)=0$. | (4.114) |
| $k$-step predictor model | A model whose predictor uses data only up to the prediction time. | $W_y(q)=q^{-k}\widetilde W_y(q)$. | (4.114) |

## 4. State-space and physical models

| Term | Meaning | Notation or equation | Chapter reference |
|---|---|---|---|
| State-space model | A first-order vector difference or differential equation with an auxiliary state. | $x(t+1)=Ax(t)+Bu(t)$, $y(t)=Cx(t)$. | (4.59), (4.77) |
| Physical parameterization | Parameters correspond to physical coefficients such as inertia, friction, resistance, or thermal conductivity. | $F(\theta)$ and $G(\theta)$. | (4.59)–(4.76) |
| Zero-order hold | An input is constant over each sampling interval. | $u(t)=u_k$ for $kT\le t<(k+1)T$. | (4.63) |
| Exact discretization | Discrete model obtained by solving the continuous-time state equation exactly under a zero-order hold. | $A_d=e^{FT}$, $B_d=\int_0^T e^{F\tau}G\,d\tau$. | (4.64)–(4.65) |
| Process noise | Random disturbance entering the state equation. | $w(t)$ in $x(t+1)=Ax(t)+Bu(t)+w(t)$. | (4.81)–(4.82) |
| Measurement noise | Random disturbance added to the output measurement. | $v(t)$ in $y(t)=Cx(t)+v(t)$. | (4.81)–(4.82) |
| Kalman gain | Gain multiplying the current innovation in the state update. | $K=(APC^{\mathsf T}+R_{12})(CPC^{\mathsf T}+R_2)^{-1}$. | (4.83)–(4.84) |
| Innovations form | State-space representation in which the current prediction error is an explicit input. | $x^+=Ax+Bu+Ke$, $y=Cx+e$. | (4.88) |
| Riccati equation | The stationary covariance equation used to compute the Kalman gain. | Equation (4.84a). | (4.84a) |

## 5. Identifiability

| Term | Meaning | Notation or equation | Chapter reference |
|---|---|---|---|
| Identifiable | A parameter value is unique within a model structure when equal models imply equal parameters. | $\mathcal M(\theta)=\mathcal M(\theta^*)\Rightarrow\theta=\theta^*$. | (4.127) |
| Globally identifiable | The uniqueness property holds for every admissible parameter value. | Strict or almost-everywhere global identifiability. | Definitions 4.6–4.8 |
| Locally identifiable | The uniqueness property holds in a neighborhood of the parameter value. | $\mathcal M(\theta)=\mathcal M(\theta^*)$ near $\theta^*$. | (4.128) |
| Predictor gradient | Derivative of the predictor filters with respect to the parameter vector. | $\Psi(z,\theta)=\partial W(z,\theta)/\partial\theta$. | (4.118) |
| Gram matrix | Frequency-integrated sensitivity matrix used to test local identifiability. | $\Gamma_1=(2\pi)^{-1}\int\Psi\Psi^*d\omega$. | Problem 4G.4 |
| Common factor | A polynomial factor shared by numerator and denominator. | $B(q)=B_0(q)L(q)$ and $F(q)=F_0(q)L(q)$. | Section 4.6 |
| Coprime polynomials | Polynomials with no nonconstant common factor. | $B$ and $F$ are coprime. | Theorem 4.1 |
| Left coprime | Matrix polynomials have no common non-unimodular left divisor. | $P$ and $Q$ are left coprime. | Appendix 4A |

## 6. Multivariable concepts

| Term | Meaning | Notation or equation | Chapter reference |
|---|---|---|---|
| MIMO system | A system with vector input and vector output. | $u(t)\in\mathbb R^m$, $y(t)\in\mathbb R^p$. | (4.49) |
| Matrix polynomial | A polynomial whose coefficients are matrices. | $A(q)=I+A_1q^{-1}+\cdots+A_{n_a}q^{-n_a}$. | (4.50) |
| Matrix fraction description | A transfer matrix expressed as a ratio of matrix polynomials. | $G(q)=A^{-1}(q)B(q)$. | (4.51)–(4.58) |
| Block Hankel matrix | A matrix with equal Markov parameters along its block antidiagonals. | $\mathcal H=[H_{i+j}]$. | Appendix 4A |
| Controllability | Ability of inputs and process-noise channels to excite all state directions. | Rank of $[B\ AB\ \cdots\ A^{n-1}B]$. | Appendix 4A |
| Observability | Ability to reconstruct state directions from outputs. | Rank of $[C^{\mathsf T}\ (CA)^{\mathsf T}\ \cdots]^{\mathsf T}$. | Appendix 4A |

## Repository links

- [Chapter 4 README](README.md)
- [Equation map](equation-map.md)
- [Concept map](concept-map.md)
- [Synthetic-data guide](synthetic-data-guide.md)
- [Simulation overview](simulations/README.md)
