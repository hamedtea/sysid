# HYMN Sensor-Fusion Scenario

This document defines one application experiment using the HYMN dataset. It
does not replace the general Chapter 7 explanation in
[README.md](README.md), [concept-map.md](concept-map.md), or
[glossary.md](glossary.md).

## 1. Dataset and experiment question

HYMN is a multi-technology positioning dataset containing measurements from
GNSS, Bluetooth Low Energy, WiFi, UWB, and 5G NR together with processed data,
reference data, timestamps, and ground-truth information. The official
repository and its data dictionary are the authority for release-specific file
names, columns, coordinate conventions, and preprocessing details.

The experiment question is:

> Given the HYMN measurements available for one device and one observation
> window, which parameterized sensor-fusion mapping gives the smallest
> position error on spatially held-out HYMN samples?

The first experiment is deliberately **static**. A sample represents one
measurement window associated with a stationary or reference-position
condition. The sample index is not interpreted as a physical time trajectory.
Dynamic and asynchronous state-space models will be added only after the
static baseline has been checked.

## 2. HYMN sources

Use the official sources below when obtaining and citing the data:

1. [HYMN project page](https://paulschwarzbach.github.io/hymn/)
2. [Official HYMN dataset repository](https://github.com/TUD-ITVS/HYMN-dataset)
3. [Processed-data README and data dictionary](https://github.com/TUD-ITVS/HYMN-dataset/blob/main/data/processed/README.md)
4. [Reference-data documentation](https://github.com/TUD-ITVS/HYMN-dataset/tree/main/data/reference)
5. [HYMN dataset on Zenodo](https://doi.org/10.5281/zenodo.17979434)
6. [HYMN data descriptor](https://doi.org/10.1109/IEEEDATA.2026.3691044)
7. [HYMN descriptor preprint](https://arxiv.org/abs/2604.20349)

Before processing, record the dataset release, download date, file checksums,
license information, and the exact documentation version used by the
experiment.

## 3. Experiment boundary

The model maps selected HYMN sensor features to a surveyed position.

### Inputs

For the complete technology configuration, partition the input feature vector
into five technology blocks:

$$
u_k
=
\begin{bmatrix}
\phi_{\mathrm{GNSS},k}\\
\phi_{\mathrm{BLE},k}\\
\phi_{\mathrm{WiFi},k}\\
\phi_{\mathrm{UWB},k}\\
\phi_{\mathrm{5G},k}
\end{bmatrix}
\in\mathbb{R}^{m}.
$$

The components of each $\phi_{j,k}$ must be selected from the released HYMN
data dictionary. The experiment must not invent column names or silently
substitute a different measurement for a missing field.

For every technology block, keep metadata that distinguishes a missing
measurement from a measured zero. A useful augmented representation is

$$
u_k^{\mathrm{aug}}
=
\begin{bmatrix}
u_k\\
m_{1,k}\\
\vdots\\
m_{5,k}\\
\Delta_{1,k}\\
\vdots\\
\Delta_{5,k}\\
n_{1,k}\\
\vdots\\
n_{5,k}
\end{bmatrix},
$$

where $m_{j,k}$ is an availability indicator, $\Delta_{j,k}$ is the age of the
latest measurement from technology group $j$, and $n_{j,k}$ is the number of
valid observations contributing to the window summary. These are experiment
features, not assumptions that every HYMN file contains identical columns.

### Output

Use the HYMN ground-truth position as the identification output:

$$
y_k
=
p_{\mathrm{GT},k}
=
\begin{bmatrix}
X_{\mathrm{GT},k}\\
Y_{\mathrm{GT},k}\\
Z_{\mathrm{GT},k}
\end{bmatrix}.
$$

If the selected HYMN reference data support only a horizontal evaluation for
the chosen subset, define a two-dimensional output
$p_{\mathrm{GT},k}=[X_{\mathrm{GT},k},Y_{\mathrm{GT},k}]^\mathsf{T}$ and state
that choice in the experiment configuration.

Ground truth is used as the target and evaluation reference. It must not be
copied into the input vector.

## 4. HYMN data-flow diagram

~~~mermaid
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
    A["HYMN raw and processed data"]
    B["Metadata and timestamps"]
    C["Windowed feature vector"]
    D["Static fusion model"]
    E["Estimated position"]
    F["Ground-truth position"]
    G["Spatial split and error analysis"]

    A --> B
    A --> C
    B --> C
    C --> D
    D --> E
    E --> G
    F --> G
    C --> G
~~~

## 5. Static-window construction

Choose a window reference time $\tau_k$ and a half-width $h$. The observations
assigned to sample $k$ are

$$
\mathcal{W}_k
=
\left\{
n:
\left\lvert t_n-\tau_k\right\rvert\le h
\right\}.
$$

For each technology group, compute only summaries supported by the selected
HYMN fields, such as a mean, median, spread, valid-count, or quality summary.
Save the time interval, contributing record identifiers, availability mask,
and measurement ages with the resulting feature row.

The static construction must follow these rules:

- use the official timestamp fields and document the time zone or time
  convention;
- choose windows from stationary or reference-position intervals, not merely
  from consecutive row numbers;
- preserve asynchronous availability with masks and ages;
- do not forward-fill an unavailable wireless measurement without recording
  that imputation explicitly;
- do not mix coordinate frames;
- do not use a ground-truth field as a predictor feature;
- keep the raw-to-feature manifest so every feature row is traceable.

If the selected HYMN subset does not contain enough stationary or reference
intervals, stop the static experiment and report that limitation instead of
relabeling a moving trajectory as static.

## 6. Chapter 7 model structure

For each candidate model family $\mathcal{M}_i$, define

$$
\mathcal{M}_i:
D_{\mathcal{M}_i}
\ni\theta_i
\longmapsto
\widehat{p}_k(\theta_i).
$$

The first candidate is a static affine MIMO regression. Define

$$
\phi_k
=
\begin{bmatrix}
1\\
u_k^{\mathrm{aug}}
\end{bmatrix},
\qquad
\widehat{p}_k
=
\Theta^\mathsf{T}\phi_k.
$$

With one row per window,

$$
Y=\Phi\Theta+E,
$$

where $Y$ contains ground-truth position rows, $\Phi$ contains feature rows,
and $E$ contains position residuals. The least-squares baseline is

$$
\widehat{\Theta}_{\mathrm{LS}}
=
\left(\Phi^\mathsf{T}\Phi\right)^{-1}
\Phi^\mathsf{T}Y,
$$

when the design is full rank. Implement the computation with QR or SVD rather
than explicitly forming the inverse.

The first ablation table should compare:

1. GNSS only;
2. GNSS plus BLE;
3. GNSS plus BLE plus WiFi;
4. GNSS plus BLE plus WiFi plus UWB;
5. all five HYMN technology groups, including 5G NR when available;
6. the complete feature set with and without availability, age, and count
   features.

These are nested input configurations, not claims that one technology is
always better. The valid sample count and missingness pattern must be reported
for every row.

## 7. Prediction-error criterion

For candidate model $\mathcal{M}_i$, define the position prediction error

$$
\varepsilon_{i,k}
=
p_{\mathrm{GT},k}
-
\widehat{p}_{i,k}(\theta_i).
$$

For a three-dimensional output, use a weighted quadratic criterion:

$$
V_{i,N}(\theta_i)
=
\frac{1}{N}
\sum_{k=1}^{N}
\frac{1}{2}
\varepsilon_{i,k}^\mathsf{T}
\Lambda^{-1}
\varepsilon_{i,k},
\qquad
\Lambda\succ0.
$$

The estimated parameters are

$$
\widehat{\theta}_{i,N}
=
\underset{\theta_i\in D_{\mathcal{M}_i}}{\operatorname{arg\,min}}
\;
V_{i,N}(\theta_i).
$$

Use the same coordinate convention, output weighting, feature scaling policy,
and error definition for every candidate. If the components have already been
scaled to comparable units, state that explicitly; otherwise choose $\Lambda$
from the training data only and freeze it before test evaluation.

## 8. Spatial validation design

The main evaluation split is spatial or reference-point grouped:

1. group rows by HYMN reference point, stationary site, or another documented
   physical-location identifier;
2. assign complete groups to training and test partitions;
3. fit preprocessing parameters and model coefficients on training groups
   only;
4. evaluate the prediction errors on held-out groups;
5. repeat with grouped folds if the available sample count permits.

Do not use a random row split as the only result. Rows from one stationary
location can otherwise occur in both partitions and make the model appear to
generalize when it has memorized a location.

## 9. Metrics and required outputs

Report, at minimum:

- horizontal position RMSE;
- three-dimensional position RMSE when the vertical coordinate is modeled;
- median Euclidean position error;
- 95th-percentile Euclidean position error;
- component-wise residual bias and covariance;
- error by indoor, outdoor, and transition condition when those labels are
  available;
- error by technology-availability pattern;
- number of windows and valid observations used by each technology block.

Save:

- a dataset-release and preprocessing manifest;
- the window-level feature table;
- the train/test group identifiers;
- fitted model parameters and feature-scaling parameters;
- predictions and residuals;
- metrics in machine-readable form;
- figures showing coverage, residuals, and error distributions.

## 10. Scope of the first experiment

This experiment does not yet claim to solve:

- dynamic trajectory estimation;
- a causal recursive filter for deployment;
- perfect synchronization of all raw technology streams;
- a Kalman or asynchronous state-space estimator;
- wireless channel impulse-response estimation.

Those are later experiments. The present goal is narrower: establish a
traceable static HYMN feature-to-position baseline and compare parameterized
models using the Chapter 7 prediction-error viewpoint.

## References

- [HYMN project page](https://paulschwarzbach.github.io/hymn/)
- [HYMN official repository](https://github.com/TUD-ITVS/HYMN-dataset)
- [HYMN processed-data documentation](https://github.com/TUD-ITVS/HYMN-dataset/blob/main/data/processed/README.md)
- [HYMN reference-data documentation](https://github.com/TUD-ITVS/HYMN-dataset/tree/main/data/reference)
- [HYMN dataset DOI](https://doi.org/10.5281/zenodo.17979434)
- [HYMN descriptor DOI](https://doi.org/10.1109/IEEEDATA.2026.3691044)
- Ljung, L. (1999). *System Identification: Theory for the User*. 2nd edition.
  Prentice Hall. Chapter 7.
