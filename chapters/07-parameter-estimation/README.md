# Chapter 7 — Parameter Estimation Methods

This chapter is based on Chapter 7 of Lennart Ljung, *System Identification:
Theory for the User*, 2nd edition, Prentice Hall, 1999.

Chapter 7 starts after a model structure has been chosen. The task is to use a
finite data record to select the parameter vector that makes the model agree
with the observations under a declared prediction and loss definition. The
chapter therefore connects four objects:

1. a model structure and its parameter domain;
2. a predictor constructed from the data available at each prediction time;
3. a prediction error and a criterion for measuring it;
4. an estimation rule that returns a parameter value.

The chapter is about parameter estimation, not about silently choosing the
model order, delay, coordinate frame, or data split. Those choices are part of
the experiment design and must be recorded separately.

## Learning objectives

After studying this chapter, you should be able to:

- distinguish a model structure from an estimation method;
- define a predictor from a parameterized model and a data record;
- formulate prediction errors and prediction-error criteria;
- explain how a prefilter, loss function, and output weighting affect an
  estimate;
- derive least squares from a linear regression and a quadratic criterion;
- relate maximum likelihood to a probabilistic model for the prediction error;
- write correlation equations and explain the role of instruments;
- identify the assumptions required for a useful instrumental-variable
  estimate;
- distinguish a frequency-domain data fit from a time-domain fit interpreted
  with Parseval's relation;
- separate training performance, validation performance, and uncertainty in
  the estimated parameters.

## Repository resources

- [Chapter 7 concept map](concept-map.md) — dependencies among the estimation
  methods and their principal equations;
- [Chapter 7 glossary](../../../glossary.md) — definitions and notation;
- [HYMN experiment README](sensor-fusion-experiment/README.md) — data
  preparation and generated-artifact details.

## The common estimation problem

Let the model structure be a mapping from an admissible parameter domain to a
set of candidate models:

~~~math
\mathcal{M}^{*}
=
\left\{
\mathcal{M}(\theta):
\theta\in D_{\mathcal{M}}
\right\}.
~~~

The data record is denoted by

~~~math
Z^N=\{u(1),y(1),\ldots,u(N),y(N)\}.
~~~

For a one-step predictor, only data available before time $t$ may be used:

~~~math
\widehat{y}(t\mid\theta)
=
g\left(\theta,Z^{t-1}\right).
~~~

For a linear model, the predictor can be expressed with parameter-dependent
filters:

~~~math
\widehat{y}(t\mid\theta)
=
W_y(q,\theta)y(t)
+W_u(q,\theta)u(t),
~~~

where the filters are understood in their causal prediction form. The
prediction error is

~~~math
\varepsilon(t,\theta)
=
y(t)-\widehat{y}(t\mid\theta).
~~~

The data record, predictor, and prediction horizon must be kept fixed when
candidate parameter values are compared. Otherwise the reported criterion
values do not refer to the same estimation problem.

## Chapter organization

### Section 7.1 — Guiding principles

An identification method is a rule that maps a data record to an estimate:

~~~math
\widehat{\theta}_N
=
\mathcal{E}_N(Z^N).
~~~

The model structure describes what can be represented; the estimation method
describes how one member of that structure is selected. For example, ARX,
output-error, state-space, and nonlinear regressions are model structures.
Prediction-error minimization, least squares, maximum likelihood, correlation
methods, and instrumental variables are estimation methods or estimation
constructions.

This distinction matters in practice. A poor model structure cannot generally
be repaired by a better optimizer, and a good structure can still produce a
misleading result when the data do not excite its parameters.

### Section 7.2 — Prediction-error methods

A stable prefilter $L(q)$ and a loss function $\ell$ define the filtered error
and finite-sample criterion:

~~~math
\varepsilon_F(t,\theta)
=
L(q)\varepsilon(t,\theta),
~~~

~~~math
V_N(\theta,Z^N)
=
\frac{1}{N}
\sum_{t=1}^{N}
\ell\left(\varepsilon_F(t,\theta)\right).
~~~

The prediction-error estimate is

~~~math
\widehat{\theta}_N
=
\underset{\theta\in D_{\mathcal{M}}}{\operatorname{arg\,min}}
\;V_N(\theta,Z^N).
~~~

For scalar output and quadratic loss,

~~~math
\ell(\varepsilon)=\frac{1}{2}\varepsilon^2.
~~~

For a $p$-dimensional output, a weighted quadratic loss is

~~~math
\ell_t(\varepsilon)
=
\frac{1}{2}
\varepsilon^\top\Lambda_t^{-1}\varepsilon,
\qquad
\Lambda_t\succ0.
~~~

The weighting matrix gives the output components a common criterion. It must
be chosen from information available to the estimator and kept fixed when
validation performance is reported. A time-varying weight can represent
known reliability differences, but it must not hide missingness or silently
change the definition of the target.

For a vector error sequence, the unweighted sample second-moment matrix is

~~~math
Q_N(\theta)
=
\frac{1}{N}
\sum_{t=1}^{N}
\varepsilon(t,\theta)\varepsilon^\top(t,\theta).
~~~

The quadratic scalar criterion can equivalently be written using
$\frac{1}{2}\operatorname{tr}(Q_N\Lambda^{-1})$. A prefilter changes the
frequency weighting of the error; it is therefore part of the estimator, not
just a plotting operation.

### Section 7.3 — Linear regression and least squares

A linear regression is linear in the unknown parameter vector:

~~~math
\widehat{y}(t\mid\theta)
=
\varphi^\top(t)\theta+\mu(t),
~~~

where $\varphi(t)$ is known and $\mu(t)$ is a known offset. With
$\mu(t)=0$, the quadratic criterion becomes

~~~math
V_N(\theta)
=
\frac{1}{N}
\sum_{t=1}^{N}
\left[y(t)-\varphi^\top(t)\theta\right]^2.
~~~

Define the normal-equation quantities

~~~math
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
~~~

If $R_N$ is nonsingular, the least-squares solution is

~~~math
\widehat{\theta}_{\mathrm{LS}}=R_N^{-1}f_N.
~~~

The formula describes the solution; numerical code should normally use QR or
SVD rather than explicitly forming $R_N^{-1}$. If the regression matrix is
rank deficient, the parameterization, excitation, or regularization must be
reconsidered.

For multiple outputs, write the data equation as

~~~math
Y=\Phi\Theta+E.
~~~

When the design has full column rank,

~~~math
\widehat{\Theta}_{\mathrm{LS}}
=
\left(\Phi^\top\Phi\right)^{-1}\Phi^\top Y.
~~~

Least squares is a PEM special case: use a linear predictor, a quadratic loss,
and no additional prefilter. Its estimate can nevertheless be biased when the
regressor is correlated with the equation error. Persistent excitation gives
information about the parameters, but it does not by itself remove
regressor--noise correlation.

### Section 7.4 — Statistical estimation and maximum likelihood

A statistical model specifies both the predictor and a probability law for
the resulting errors. The likelihood of the observed record is written as

~~~math
f_y\left(y^N;\theta\right),
~~~

and the maximum-likelihood estimate is defined by Eq. (7.70):

~~~math
\widehat{\theta}_{\mathrm{ML}}
=
\underset{\theta\in D_{\mathcal{M}}}{\operatorname{arg\,max}}
\;f_y\left(y^N;\theta\right).
~~~

The observed record $y^N$ is held fixed while the likelihood is maximized
over $\theta$. The prior density $g(\theta)$ does not appear in Eq. (7.70);
including it changes the estimator from maximum likelihood (ML) to
maximum a posteriori (MAP).

The simple Gaussian example associated with Eq. (7.71) assumes independent
observations with a common unknown mean $\theta_0$ and known variances
$\lambda_t$:

~~~math
y(t)\sim\mathcal{N}\left(\theta_0,\lambda_t\right),
\qquad t=1,\ldots,N.
~~~

For comparison, the corresponding MAP form is

~~~math
\widehat{\theta}_{\mathrm{MAP}}
=
\underset{\theta}{\operatorname{arg\,max}}
\;f_y\left(y^N;\theta\right)g(\theta).
~~~

Equivalently, one minimizes the negative log likelihood. Under a conditional
independence description with error density $f_e$,

~~~math
V_N^{\mathrm{ML}}(\theta)
=
-\frac{1}{N}
\sum_{t=1}^{N}
\log f_e\left(\varepsilon(t,\theta),t;\theta\right).
~~~

For Gaussian errors with covariance $\Lambda_t$, the terms depending on the
error have the form

~~~math
\frac{1}{2}
\log\det\Lambda_t
+
\frac{1}{2}
\varepsilon^\top(t,\theta)
\Lambda_t^{-1}
\varepsilon(t,\theta).
~~~

Least squares and maximum likelihood coincide only under the corresponding
Gaussian and covariance assumptions, with the same predictor, initial-state
treatment, and data record. Maximum likelihood also provides the setting for
Fisher information, the Cramér--Rao bound, and asymptotic uncertainty
approximations. A maximum-a-posteriori estimate adds a prior density, while
regularization adds an explicit penalty or constraint.

### Section 7.5 — Correlation methods

At the correct parameter, a prediction error should contain no predictable
component in the selected past data. A sample correlation vector is

~~~math
g_N(\theta)
=
\frac{1}{N}
\sum_{t=1}^{N}
\zeta(t,\theta)
a\left(\varepsilon_F(t,\theta)\right).
~~~

The population requirement is $g_N(\theta)\to0$ at the true parameter under
the relevant assumptions. The vector $\zeta$ may contain delayed inputs,
outputs, or reconstructed signals; $a$ is a chosen scalar or vector
transformation. If there are more correlation equations than unknowns, an
estimator can minimize a weighted norm such as

~~~math
\widehat{\theta}
=
\underset{\theta\in D_{\mathcal{M}}}{\operatorname{arg\,min}}
\;g_N^\top(\theta)Q g_N(\theta),
\qquad
Q\succeq0.
~~~

Correlation equations are useful both as estimation conditions and as model
diagnostics. A small residual can result from weak excitation or an
overly-flexible weighting, so the equation set and its conditioning should be
reported.

### Section 7.6 — Instrumental-variable methods

For a scalar linear regression with equation error $v(t)$, an instrument
$\zeta(t)$ replaces the regressor in the orthogonality condition. One common
finite-sample form is

~~~math
\widehat{\theta}_{\mathrm{IV}}
=
\left[
\sum_{t=1}^{N}\zeta(t)\varphi^\top(t)
\right]^{-1}
\left[
\sum_{t=1}^{N}\zeta(t)y(t)
\right].
~~~

An admissible instrument must satisfy two different requirements:

~~~math
\mathbb{E}\left[\zeta(t)\varphi^\top(t)\right]
\text{ has full column rank},
~~~

~~~math
\mathbb{E}\left[\zeta(t)v(t)\right]=0.
~~~

The first is relevance: the instrument must contain information about the
regressor. The second is exogeneity: the instrument must not contain the
disturbance component that biases least squares. Past external inputs are
common open-loop candidates. Closed-loop operation, feedback, and no-input
records require a more careful instrument construction.

### Section 7.7 — Frequency-domain estimation

Chapter 6 uses Fourier-domain quantities for nonparametric analysis. Chapter 7
also considers the case in which Fourier-domain input--output pairs are the
data supplied to a parametric estimator. A linear frequency-domain model can
be written as

~~~math
Y_N(\omega_k)
=
G\left(\mathrm{e}^{\mathrm{i}\omega_k},\theta\right)U_N(\omega_k)
+
H\left(\mathrm{e}^{\mathrm{i}\omega_k},\theta\right)E_N(\omega_k).
~~~

With a fixed noise weighting, a residual criterion has the form

~~~math
V_N^{\mathrm{fd}}(\theta)
=
\frac{1}{N_\omega}
\sum_{k=1}^{N_\omega}
r_k^*(\theta)W_k r_k(\theta),
~~~

where

~~~math
r_k(\theta)
=
Y_N(\omega_k)
-G\left(\mathrm{e}^{\mathrm{i}\omega_k},\theta\right)U_N(\omega_k).
~~~

If the noise transfer function depends on $\theta$, the likelihood also
contains model-dependent weighting and determinant or normalization terms. A
frequency-domain fit is therefore defined by the frequency samples, the
weights, the noise assumptions, and the treatment of unexcited frequencies;
the plotted ETFE alone is not an estimator specification.

### Section 7.8 — Summary

The methods in this chapter share the following pipeline:

~~~math
\text{data record}
\longrightarrow
\text{predictor}
\longrightarrow
\text{prediction error}
\longrightarrow
\text{criterion or orthogonality equations}
\longrightarrow
\text{parameter estimate}.
~~~

Their differences are assumptions and weighting choices, not unrelated model
definitions:

| Method | Main construction | Main condition to check |
|---|---|---|
| PEM | Minimize a loss of filtered prediction errors | Predictor, loss, weighting, and initialization are fixed |
| Least squares | Quadratic loss for a linear regression | Regressor rank and regressor--error correlation |
| Maximum likelihood | Maximize a probability density for the record | Error distribution and covariance model are credible |
| Correlation method | Make selected error--data correlations small | Instruments or past-data vectors are informative |
| Instrumental variables | Use exogenous variables in orthogonality equations | Relevance and exogeneity hold simultaneously |
| Frequency-domain fit | Fit Fourier-domain residuals with stated weights | Frequency grid, excitation, and noise weighting are documented |

## Practical estimation checklist

Before fitting parameters, record:

- the model structure, parameter domain, and prediction horizon;
- the exact data record and the treatment of initial conditions;
- the predictor and the samples used by each regressor;
- the loss function, prefilter, output scaling, and weighting matrix;
- the handling of missing observations and invalid measurements;
- the numerical algorithm, stopping rule, and conditioning diagnostics;
- the training, validation, and test partitions;
- the uncertainty or sensitivity calculation used to qualify the estimate.

Compare candidate models only after fixing the target, coordinate convention,
criterion, scaling policy, and evaluation record. A lower training criterion
does not by itself establish better prediction on a new record.

## Application in this repository

The [HYMN experiment folder](sensor-fusion-experiment/README.md) contains an
application of the Chapter 7 estimation framework. It builds a finite-width
input matrix from the upstream HYMN tables and keeps the raw dataset outside
this repository. The experiment is an application of the chapter's estimation
logic, not a replacement for the general theory.

## Related chapters

- [Chapter 2 — Time-invariant linear systems](../02-time-invariant-linear-systems/README.md)
- [Chapter 3 — Simulation, prediction, and control](../03-simulation-prediction-control/README.md)
- [Chapter 4 — Models of linear time-invariant systems](../04-models-of-linear-time-invariant-systems/README.md)
- [Chapter 5 — Models for time-varying and nonlinear systems](../05-models-for-time-varying-and-nonlinear-systems/README.md)
- [Chapter 6 — Nonparametric time- and frequency-domain methods](../06-nonparametric-time-and-frequency-domain-methods/README.md)

## Reference

Ljung, L. (1999). *System Identification: Theory for the User*. 2nd edition.
Prentice Hall. Chapter 7, “Parameter Estimation Methods.”
