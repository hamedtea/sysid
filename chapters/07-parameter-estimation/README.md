# Chapter 7 — Parameter Estimation Methods

This chapter follows Chapter 7 of Lennart Ljung, *System Identification:
Theory for the User*, 2nd edition, Prentice Hall, 1999.

The chapter assumes that a model structure has already been selected. The
problem is then to use a data record to estimate the parameter vector and to
define what it means for one candidate model to be better than another.

The central idea is predictive:

1. define a parameterized model structure;
2. compute the prediction produced by each parameter value;
3. form prediction errors;
4. measure those errors with a stated criterion;
5. estimate the parameter value that gives the best criterion value.

This file is the general Chapter 7 guide. The HYMN application is kept
separately in [sensor-fusion-scenario.md](sensor-fusion-scenario.md).

## Purpose

Chapter 7 separates two decisions that are often confused:

- the **model structure** specifies which models are allowed;
- the **parameter-estimation method** selects parameters inside that structure.

For example, choosing an ARX, output-error, state-space, or nonlinear model
family is a model-structure decision. Estimating the coefficients of the
chosen family by prediction-error minimization, least squares, maximum
likelihood, correlation equations, or instrumental variables is an estimation
decision.

## Learning objectives

After studying this chapter, you should be able to:

- define a model structure and its parameter domain;
- describe a predictor as a function of past data and parameters;
- define a prediction error from measured and predicted outputs;
- formulate a prediction-error criterion;
- explain the role of a stable prefilter and a loss function;
- extend a scalar quadratic criterion to multi-output data;
- recognize least squares as a special case of prediction-error methods;
- explain the statistical interpretation of maximum likelihood;
- formulate correlation equations for prediction errors;
- explain why instrumental variables can remove bias caused by
  regressor--noise correlation;
- distinguish time-domain data fitting from fitting Fourier-domain data;
- separate a good training fit from evidence that the selected model is useful
  for another data record.

## Chapter organization

### Section 7.1 — Guiding principles behind parameter estimation methods

This section introduces the model set, the parameter vector, the data record,
the predictor, the prediction error, and the estimation method. A model is
judged by how well it predicts the observed outputs under a declared
definition of prediction.

For a model structure, denote the model structure by

$$
\mathcal{M}.
$$

The model set is

$$
\mathcal{M}^{*}
=
\left\{
\mathcal{M}(\theta):
\theta\in D_{\mathcal{M}}
\right\}.
$$

A general predictor can be written as

$$
\widehat{y}(t\mid\theta)
=
g\left(\theta,Z^{t-1}\right),
$$

where $Z^{t-1}$ contains the data available before time $t$. For a linear
predictor, Ljung writes the mapping in filter form:

$$
\widehat{y}(t\mid\theta)
=
W_y(q,\theta)y(t)
+
W_u(q,\theta)u(t).
$$

The associated prediction error is

$$
\varepsilon(t,\theta)
=
y(t)-\widehat{y}(t\mid\theta).
$$

### Section 7.2 — Minimizing prediction errors

The prediction-error method filters the error with a stable prefilter
$L(q)$ and evaluates a loss function:

$$
\varepsilon_F(t,\theta)
=
L(q)\varepsilon(t,\theta).
$$

The general criterion is

$$
V_N(\theta,Z^N)
=
\frac{1}{N}
\sum_{t=1}^{N}
\ell\left(\varepsilon_F(t,\theta)\right).
$$

The prediction-error estimate is

$$
\widehat{\theta}_N
=
\underset{\theta\in D_{\mathcal{M}}}{\operatorname{arg\,min}}
\;
V_N(\theta,Z^N).
$$

This family of methods is called prediction-error identification methods, or
PEM. The particular method depends on the model structure, the loss
function, the prefilter, and how the minimization is carried out.

For a scalar output, the common quadratic loss is

$$
\ell(\varepsilon)
=
\frac{1}{2}\varepsilon^2.
$$

For a $p$-dimensional output, a weighted quadratic loss is

$$
\ell(\varepsilon)
=
\frac{1}{2}
\varepsilon^\top
\Lambda^{-1}
\varepsilon,
\qquad
\Lambda\succ0.
$$

The matrix $\Lambda$ determines how output components are weighted. A
time-varying loss can assign different weights to observations with different
reliability.

For a multi-output error sequence, one may first form

$$
Q_N(\theta)
=
\frac{1}{N}
\sum_{t=1}^{N}
\varepsilon(t,\theta)\varepsilon^\top(t,\theta)
$$

and then use a scalar function of $Q_N$. The weighted quadratic criterion is
obtained from

$$
h(Q)
=
\frac{1}{2}
\operatorname{tr}\left(Q\Lambda^{-1}\right).
$$

For linear time-invariant models, Parseval's relation gives a frequency-domain
interpretation of a quadratic prediction-error criterion. This does not turn
every time-domain experiment into a frequency-domain experiment; it explains
which frequency components receive weight when the error is filtered and
summed in time.

### Section 7.3 — Linear regressions and the least-squares method

A linear regression predictor is linear in the unknown parameter vector:

$$
\widehat{y}(t\mid\theta)
=
\varphi^\top(t)\theta+\mu(t).
$$

Here $\varphi(t)$ is the known regression vector and $\mu(t)$ is a known
offset, which is often zero. With $\mu(t)=0$, the prediction error is

$$
\varepsilon(t,\theta)
=
y(t)-\varphi^\top(t)\theta.
$$

The least-squares criterion is

$$
V_N(\theta)
=
\frac{1}{N}
\sum_{t=1}^{N}
\left[
y(t)-\varphi^\top(t)\theta
\right]^2.
$$

Define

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

When $R_N$ is nonsingular,

$$
\widehat{\theta}_{\mathrm{LS}}
=
R_N^{-1}f_N.
$$

For a multi-output regression, let $\Phi$ contain the regressors row by row,
let $Y$ contain the output rows, and let $\Theta$ contain the parameter
matrix:

$$
Y=\Phi\Theta+E.
$$

Then

$$
\widehat{\Theta}_{\mathrm{LS}}
=
\left(\Phi^\top\Phi\right)^{-1}
\Phi^{\top}Y,
$$

provided the inverse exists. In numerical work, QR or SVD should be preferred
to explicitly forming the inverse.

The least-squares estimate is a PEM special case: use a linear regression
structure, no prefilter, and a quadratic loss. Its large-sample behavior
depends on excitation and on the relation between the regressors and the
equation-error sequence. In particular, colored or correlated equation-error
noise can make ordinary least squares biased.

### Section 7.4 — Statistical framework and maximum likelihood

The statistical framework treats the observations as realizations of random
variables. A complete probabilistic model specifies both the predictor and a
probability density for the prediction errors.

The maximum-likelihood estimate is

$$
\widehat{\theta}_{\mathrm{ML}}
=
\underset{\theta}{\operatorname{arg\,max}}
\;
f_y\left(\theta;y^N\right),
$$

where $f_y$ is the likelihood of the observed data. Equivalently, it minimizes
the negative log likelihood.

If the prediction errors are conditionally independent with density
$f_e(\varepsilon,t;\theta)$, the criterion can be written as

$$
V_N(\theta)
=
-\frac{1}{N}
\sum_{t=1}^{N}
\log
f_e\left(\varepsilon(t,\theta),t;\theta\right).
$$

For Gaussian errors with covariance $\Lambda$, the negative log likelihood
contains the quadratic term

$$
\frac{1}{2}
\varepsilon^\top
\Lambda^{-1}
\varepsilon
$$

and, when $\Lambda$ is estimated, a $\log\det\Lambda$ term. Thus a quadratic
PEM criterion is also a maximum-likelihood criterion under the corresponding
Gaussian assumptions.

This section also introduces the Fisher information matrix, the
Cramér--Rao inequality, the maximum-a-posteriori interpretation, information
criteria such as AIC, and regularization. These ideas describe uncertainty,
complexity penalties, and the statistical meaning of a fitted model; they do
not remove the need for a meaningful model structure and informative data.

### Section 7.5 — Correlating prediction errors with past data

An ideal prediction error should contain no predictable information left in the
past data. A practical version tests this by requiring a correlation vector to
be zero:

$$
\frac{1}{N}
\sum_{t=1}^{N}
\zeta(t,\theta)
a\left(\varepsilon_F(t,\theta)\right)
=
0.
$$

The vector $\zeta(t,\theta)$ is constructed from past data, and $a(\cdot)$ is
a chosen transformation, commonly the identity. If the equations are
overdetermined, the residual of these correlation equations can itself be
minimized.

Pseudolinear regression belongs to this family when the regression vector
depends on the current parameter estimate.

### Section 7.6 — Instrumental-variable methods

For a linear regression with equation error correlated with the regressors,
least squares may be biased. Instrumental-variable methods replace the
regressor in the orthogonality condition by an instrument $\zeta(t)$.

For a scalar output, the IV estimate is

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
\right],
$$

when the indicated inverse exists. Useful instruments satisfy two structural
requirements. Instrument relevance requires the following cross-moment matrix
to be nonsingular:

$$
\mathbb{E}\left[\zeta(t)\varphi^\top(t)\right]
$$

and

$$
\mathbb{E}\left[\zeta(t)v_0(t)\right]
=
0,
$$

where $v_0(t)$ is the true equation-error sequence. In open-loop operation,
past input signals are common instrument candidates because they can be
correlated with the regressors while remaining independent of the disturbance.
Closed-loop and no-input situations require more careful instrument design.

### Section 7.7 — Using frequency-domain data to fit linear models

Sometimes the measured data are already represented by Fourier-domain pairs

$$
\left\{
\left(Y(\omega_k),U(\omega_k)\right):
k=1,\ldots,N
\right\}.
$$

For a linear model,

$$
Y(\omega_k)
=
G\left(\mathrm{e}^{\mathrm{i}\omega_k},\theta\right)
U(\omega_k)
+
H\left(\mathrm{e}^{\mathrm{i}\omega_k},\theta\right)
E(\omega_k).
$$

When the noise model is fixed, a weighted frequency-domain fit has the form

$$
\widehat{\theta}
=
\underset{\theta}{\operatorname{arg\,min}}
\sum_{k=1}^{N}
\frac{
\left\lvert
Y(\omega_k)
-
G\left(\mathrm{e}^{\mathrm{i}\omega_k},\theta\right)
U(\omega_k)
\right\rvert^2
}{
\left\lvert
H\left(\mathrm{e}^{\mathrm{i}\omega_k},\theta\right)
\right\rvert^2
}.
$$

If $H$ depends on $\theta$, the likelihood also contributes terms involving
$\log\lvert H(\mathrm{e}^{\mathrm{i}\omega_k},\theta)\rvert$. The frequency
domain is therefore not merely a plotting format: the assumed noise model and
the weighting affect the estimate.

The frequency-domain approach is particularly useful when a frequency analyzer
provides the primary data or when continuous-time transfer functions are to be
fitted directly.

### Section 7.8 — Summary

The estimation methods in this chapter are different ways of using the same
basic objects:

**data** → **predictor** → **prediction error** →
**criterion or correlation equations** → **parameter estimate**.

PEM supplies the broad criterion-based framework. Least squares, maximum
likelihood, correlation methods, instrumental variables, and
frequency-domain fitting are specialized choices with different assumptions
and data requirements.

## Practical checklist

Before estimating parameters, record:

- the exact model structure and parameter domain;
- the definition of the predictor;
- the data available at each prediction instant;
- the loss function and any output weighting;
- the prefilter, if one is used;
- the treatment of initial conditions and missing samples;
- the numerical solver and conditioning diagnostics;
- the evaluation record that was not used for fitting.

Do not compare two estimates using different error definitions, different
output scalings, or different data partitions without stating that difference.

## Related chapters

- [Chapter 2 — Time-invariant linear systems](../02-time-invariant-linear-systems/)
- [Chapter 3 — Simulation, prediction, and control](../03-simulation-prediction-control/)
- [Chapter 4 — Models of linear time-invariant systems](../04-models-of-linear-time-invariant-systems/)
- [Chapter 5 — Models for time-varying and nonlinear systems](../05-models-for-time-varying-and-nonlinear-systems/)
- [Chapter 6 — Nonparametric time- and frequency-domain methods](../06-nonparametric-time-and-frequency-domain-methods/)
- [Chapter 7 concept map](concept-map.md)
- [Chapter 7 glossary](glossary.md)
- [HYMN sensor-fusion scenario](sensor-fusion-scenario.md)

## Reference

Ljung, L. (1999). *System Identification: Theory for the User*. 2nd edition.
Prentice Hall. Chapter 7, “Parameter Estimation Methods.”
