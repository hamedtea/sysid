# Chapter 7 Concept Map — Parameter Estimation Methods

This is the general concept map for Chapter 7 of Lennart Ljung's *System
Identification: Theory for the User*, 2nd edition, 1999. It does not contain
application-specific sensor or dataset names.

```mermaid
%%{init: {
  "fontSize": 18,
  "flowchart": {
    "minNodeWidth": 240,
    "wrappingWidth": 220,
    "padding": 18,
    "nodeSpacing": 40,
    "rankSpacing": 60,
    "curve": "linear"
  }
}}%%
flowchart TD
    A["Data record"]
    B["Model structure"]
    C["Predictor"]
    D["Prediction error"]
    E["Estimation criterion"]
    F["Parameter estimate"]
    G["Linear regression"]
    H["Least squares"]
    I["Statistical likelihood"]
    J["Correlation equations"]
    K["Instrumental variables"]
    L["Frequency-domain fit"]

    A --> C
    B --> C
    C --> D
    A --> D
    D --> E
    E --> F
    B --> G
    G --> H
    H --> F
    D --> I
    I --> F
    D --> J
    J --> K
    K --> F
    D --> L
    L --> F
    F -. "compare candidate structures" .-> B
```

## How to read the map

The upper path is the common estimation logic:

$$
Z^N
\longrightarrow
\mathcal{M}(\theta)
\longrightarrow
\widehat{y}(t\mid\theta)
\longrightarrow
\varepsilon(t,\theta)
\longrightarrow
V_N(\theta)
\longrightarrow
\widehat{\theta}_N.
$$

The lower branches are alternative ways to turn the prediction error into an
estimate:

- **least squares** uses a linear regression and a quadratic error criterion;
- **maximum likelihood** uses a probabilistic model for the observations or
  prediction errors;
- **correlation methods** require selected error--data correlations to vanish;
- **instrumental variables** use instruments that are informative about the
  regressors but uncorrelated with the disturbance;
- **frequency-domain fitting** uses Fourier-domain input--output data and an
  appropriate weighting or likelihood.

## Principal equations

### Model structure and predictor

$$
\mathcal{M}^{*}
=
\left\{
\mathcal{M}(\theta):
\theta\in D_{\mathcal{M}}
\right\}.
$$

$$
\widehat{y}(t\mid\theta)
=
g\left(\theta,Z^{t-1}\right).
$$

For a linear predictor:

$$
\widehat{y}(t\mid\theta)
=
W_y(q,\theta)y(t)
+
W_u(q,\theta)u(t).
$$

### Prediction error and PEM

$$
\varepsilon(t,\theta)
=
y(t)-\widehat{y}(t\mid\theta).
$$

$$
\varepsilon_F(t,\theta)
=
L(q)\varepsilon(t,\theta).
$$

$$
V_N(\theta,Z^N)
=
\frac{1}{N}
\sum_{t=1}^{N}
\ell\left(\varepsilon_F(t,\theta)\right).
$$

$$
\widehat{\theta}_N
=
\underset{\theta\in D_{\mathcal{M}}}{\operatorname{arg\,min}}
\;
V_N(\theta,Z^N).
$$

### Linear regression and least squares

$$
\widehat{y}(t\mid\theta)
=
\varphi^\top(t)\theta.
$$

$$
R_N
=
\frac{1}{N}
\sum_{t=1}^{N}
\varphi(t)\varphi^\top(t),
\qquad
f_N
=
\frac{1}{N}
\sum_{t=1}^{N}
\varphi(t)y(t).
$$

$$
\widehat{\theta}_{\mathrm{LS}}
=
R_N^{-1}f_N.
$$

For multi-output regression:

$$
Y=\Phi\Theta+E,
\qquad
\widehat{\Theta}_{\mathrm{LS}}
=
\left(\Phi^\top\Phi\right)^{-1}
\Phi^{\top}Y.
$$

### Statistical and correlation branches

Maximum likelihood:

$$
\widehat{\theta}_{\mathrm{ML}}
=
\underset{\theta}{\operatorname{arg\,max}}
\;
f_y\left(\theta;y^N\right).
$$

Correlation approach:

$$
\frac{1}{N}
\sum_{t=1}^{N}
\zeta(t,\theta)
a\left(\varepsilon_F(t,\theta)\right)
=
0.
$$

Instrumental variables for a scalar linear regression:

$$
\widehat{\theta}_{\mathrm{IV}}
=
\left[
\sum_{t=1}^{N}
\zeta(t)\varphi^\top(t)
\right]^{-1}
\left[
\sum_{t=1}^{N}
\zeta(t)y(t)
\right].
$$

### Frequency-domain branch

$$
Y(\omega_k)
=
G\left(\mathrm{e}^{\mathrm{i}\omega_k},\theta\right)
U(\omega_k)
+
H\left(\mathrm{e}^{\mathrm{i}\omega_k},\theta\right)
E(\omega_k).
$$

The branch is connected to [Chapter 6](../06-nonparametric-time-and-frequency-domain-methods/)
through the finite Fourier transform, the empirical transfer-function
estimate, spectral weighting, and Parseval's relation.

## Important distinction

The diagram shows several estimation methods, not several unrelated
definitions of a model. They all start from a model structure and a predictor.
What changes is the rule used to judge the prediction error and obtain the
parameter estimate.

## Related chapters

- [Chapter 2 — Time-invariant linear systems](../02-time-invariant-linear-systems/)
- [Chapter 3 — Simulation, prediction, and control](../03-simulation-prediction-control/)
- [Chapter 4 — Models of linear time-invariant systems](../04-models-of-linear-time-invariant-systems/)
- [Chapter 5 — Models for time-varying and nonlinear systems](../05-models-for-time-varying-and-nonlinear-systems/)
- [Chapter 6 — Nonparametric time- and frequency-domain methods](../06-nonparametric-time-and-frequency-domain-methods/)

## Reference

Ljung, L. (1999). *System Identification: Theory for the User*. 2nd edition.
Prentice Hall. Chapter 7.
