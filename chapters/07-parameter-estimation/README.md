# Chapter 7 — Parameter Estimation Methods

This chapter is based on Chapter 7 of Lennart Ljung, *System Identification:
Theory for the User*, 2nd edition, Prentice Hall, 1999.

The chapter starts after a model structure has been selected. Its purpose is to
estimate the parameter vector and define what it means for a model to be good.
The main criterion is predictive performance: a suitable model should produce
small prediction errors on data that were not used to fit it.

## Purpose

The first real-data experiment uses the HYMN multi-technology positioning
dataset to compare parameterized sensor-fusion models for position estimation.
The initial experiment is static: each sample represents an aggregated
measurement window at a surveyed reference point. Dynamic models will be added
after the static baseline has been validated.

The complete experiment definition is in
[sensor-fusion-scenario.md](sensor-fusion-scenario.md).

## Learning objectives

After studying the first part of this chapter, you should be able to:

- distinguish a model set, a model structure, and a particular model;
- express a predictor as a function of a parameter vector $\theta$;
- define a prediction error from measured and predicted outputs;
- formulate the prediction-error criterion $V_N(\theta)$;
- explain the role of a stable prefilter $L(q)$;
- extend the scalar quadratic loss to a vector-valued output;
- recognize least squares as a special case of prediction-error methods;
- construct a multivariable regression for sensor fusion;
- separate training error from validation prediction error;
- avoid target leakage when ground truth is used as the identification output.

## HYMN sensor-fusion experiment

The model boundary is

$$
u_k =
\begin{bmatrix}
u_{\mathrm{GNSS},k}\\
u_{\mathrm{BLE},k}\\
u_{\mathrm{WiFi},k}\\
u_{\mathrm{UWB},k}
\end{bmatrix},
\qquad
y_k = p_{\mathrm{GT},k} =
\begin{bmatrix}
X_{\mathrm{GT},k}\\
Y_{\mathrm{GT},k}\\
Z_{\mathrm{GT},k}
\end{bmatrix}.
$$

Here $u_k$ contains sensor measurements or engineered features, while $y_k$ is
the surveyed ground-truth position. Ground truth is the output/target and must
not be copied into the input vector.

The initial feature vector may include ranges, signal-quality variables,
availability indicators, and measurement age:

$$
u_k =
\begin{bmatrix}
\phi_{\mathrm{GNSS},k}\\
\phi_{\mathrm{BLE},k}\\
\phi_{\mathrm{WiFi},k}\\
\phi_{\mathrm{UWB},k}\\
m_k\\
\Delta_k
\end{bmatrix}.
$$

The exact fields must be selected from the HYMN processed-data dictionary. The
feature vector should preserve missingness and the asynchronous nature of the
measurements rather than silently treating every technology as continuously
available.

## Chapter organization

### Section 7.1 — Guiding principles behind parameter estimation methods

Section 7.1 defines a model structure $\mathcal{M}$, a data record $Z^N$, a
predictor, and a prediction error. The central principle is to select the
parameter value that makes the prediction errors small according to a stated
criterion.

### Section 7.2 — Minimizing prediction errors

Section 7.2 defines the general prediction-error method (PEM):

$$
\varepsilon_F(t,\theta)=L(q)\varepsilon(t,\theta),
$$

$$
V_N(\theta,Z^N)
=
\frac{1}{N}
\sum_{t=1}^{N}
\ell\!\left(\varepsilon_F(t,\theta)\right),
$$

$$
\widehat\theta_N
=
\underset{\theta\in D_{\mathcal M}}{\operatorname{arg\,min}}
V_N(\theta,Z^N).
$$

For a three-dimensional position output, the quadratic loss is

$$
\ell(\varepsilon)
=
\frac{1}{2}
\varepsilon^\mathsf{T}
\Lambda^{-1}
\varepsilon,
\qquad
\Lambda\succ0.
$$

The matrix $\Lambda$ controls the relative weighting of the position
components. It can be chosen from training-set scales, but the same weighting
must be used for every candidate model in a fair comparison.

### Section 7.3 — Linear regressions and least squares

If the predictor is linear in the parameters,

$$
\widehat y_k=\Theta^\mathsf{T}\phi_k,
$$

then the multivariable data matrices are

$$
Y=\Phi\Theta+E,
$$

and the ordinary least-squares estimate is

$$
\widehat\Theta_{\mathrm{LS}}
=
(\Phi^\mathsf{T}\Phi)^{-1}
\Phi^\mathsf{T}Y,
$$

when the inverse exists. For the static HYMN baseline,

$$
\phi_k=
\begin{bmatrix}
1\\
u_k
\end{bmatrix},
\qquad
\widehat y_k=\Theta^\mathsf{T}
\begin{bmatrix}
1\\
u_k
\end{bmatrix}.
$$

Least squares is the first PEM model to implement because it is transparent,
globally solvable for a fixed regression matrix, and provides a baseline for
more complicated model structures.

## General parameterized model structure

The Chapter 4 model-structure notation is reused in Chapter 7:

$$
\mathcal{M}_i:
D_{\mathcal M_i}\ni\theta_i
\longmapsto
\mathcal{M}_i(\theta_i).
$$

For a multivariable linear predictor,

$$
\widehat y(t\mid\theta_i)
=
W_{u,i}(q,\theta_i)u(t)
+W_{y,i}(q,\theta_i)y(t),
$$

where

$$
W_{u,i}(q,\theta_i)\in\mathbb{R}^{3\times m},
\qquad
W_{y,i}(q,\theta_i)\in\mathbb{R}^{3\times3}.
$$

For a one-step predictor, the output-feedback filter is strictly causal: it
uses only output samples that are available before the prediction instant. It
does not use the current ground-truth position during deployment.

The candidate structures may include static regression, MIMO FIR, output-error,
ARX/ARMAX diagnostics, and state-space innovations models. They must be
compared using the same spatially separated validation protocol.

## Static HYMN protocol

The first experiment uses one aggregated record per stationary measurement
window. The aggregation may contain the mean or median measurement, a robust
spread estimate, a count, an availability flag, and the time since the latest
observation for each technology.

The data split must be made by point_id or spatial region, not by randomly
splitting rows from the same stationary point. Otherwise, repeated observations
from one location can appear in both training and validation data and produce
overly optimistic errors.

The static baseline is

$$
\widehat p_k
=
\Theta^\mathsf{T}
\begin{bmatrix}
1\\
u_k
\end{bmatrix},
\qquad
\varepsilon_k
=
p_{\mathrm{GT},k}-\widehat p_k.
$$

The principal evaluation quantities are:

- three-dimensional Euclidean position error;
- component-wise RMSE in the local coordinate frame;
- median and 95th-percentile position error;
- residual mean and covariance;
- performance by technology availability and indoor/outdoor condition;
- performance on spatially held-out reference points.

## Planned model-comparison sequence

1. Static MIMO least-squares regression.
2. Static regression with explicit availability and measurement-age features.
3. MIMO FIR models after a justified fusion time grid is defined.
4. Output-error and noise-model extensions when temporal structure is supported.
5. ARX/ARMAX as diagnostic predictor structures.
6. State-space and innovations models for sequential fusion, missing data, and
   asynchronous measurements.

An ARX model that uses lagged ground-truth outputs is useful as a diagnostic,
but it is not automatically deployable: ground truth will not be available at
test time. A deployable recursive model must use past fused estimates or a
state-space memory instead.

## Repository resources

- [Sensor-fusion scenario](sensor-fusion-scenario.md)
- [Chapter 7 concept map](concept-map.md)
- [Chapter 4 model structures](../04-models-of-linear-time-invariant-systems/README.md)
- [Chapter 6 nonparametric analysis](../06-nonparametric-time-and-frequency-domain-methods/README.md)

## Dataset references

- [HYMN project page](https://paulschwarzbach.github.io/hymn/)
- [Official HYMN dataset repository](https://github.com/TUD-ITVS/HYMN-dataset)
- [Processed-data documentation](https://github.com/TUD-ITVS/HYMN-dataset/blob/main/data/processed/README.md)
- [Reference-data documentation](https://github.com/TUD-ITVS/HYMN-dataset/tree/main/data/reference)
- [HYMN dataset archive, Zenodo DOI 10.5281/zenodo.17979434](https://doi.org/10.5281/zenodo.17979434)
- [HYMN data descriptor, DOI 10.1109/IEEEDATA.2026.3691044](https://doi.org/10.1109/IEEEDATA.2026.3691044)
- [HYMN data descriptor preprint](https://arxiv.org/abs/2604.20349)

## Principal book reference

Ljung, L. (1999). *System Identification: Theory for the User*. Second
edition. Prentice Hall. Chapter 7, Sections 7.1–7.3.
