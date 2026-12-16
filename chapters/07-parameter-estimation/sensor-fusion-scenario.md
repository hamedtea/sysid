# Chapter 7 — HYMN Sensor-Fusion Scenario

This scenario applies the Chapter 7 parameter-estimation methods to the HYMN
multitechnology positioning data. The goal is to estimate a position from
synchronized wireless-sensor measurements while keeping the model structure,
data split, missing-data policy, and estimation criterion explicit.

The scenario is an application of the estimation framework. It does not copy
the raw HYMN dataset into this repository.

## Objective

Construct a reproducible input--output record for two-dimensional position
estimation:

~~~math
u(k)\in\mathbb{R}^{n_u},
\qquad
y(k)\in\mathbb{R}^{2},
\qquad
k=1,\ldots,N.
~~~

The input contains fixed-width features from BLE, WiFi, UWB, GNSS, and 5G NR,
together with validity and availability indicators. The output is the
reference position of the measurement point in the HYMN local frame.

The initial experiment is static: each synchronized epoch is associated with a
stationary measurement point. A later experiment may add temporal memory or a
state-space model.

## Measurement scenario

At synchronized epoch $k$, the sensor measurements are assembled into one
finite-width vector. A conceptual partition is

~~~math
u(k)
=
\begin{bmatrix}
u_{\mathrm{BLE}}(k)\\
u_{\mathrm{WiFi}}(k)\\
u_{\mathrm{UWB}}(k)\\
u_{\mathrm{GNSS}}(k)\\
u_{\mathrm{NR5G}}(k)\\
u_{\mathrm{availability}}(k)
\end{bmatrix}.
~~~

The position target is

~~~math
y(k)
=
\begin{bmatrix}
x_{\mathrm{LOCAL,CENTER}}(p_k)\\
y_{\mathrm{LOCAL,CENTER}}(p_k)
\end{bmatrix}.
~~~

Here $p_k$ is the measurement-point label associated with epoch $k$. The
coordinates are labels from the HYMN reference data; they are not estimated
from the sensor features during construction of the record.

## Synchronized data record

The merged HYMN table supplies the synchronization index. Its `idx_*` columns
identify the matching rows in the technology-specific tables. The experiment
therefore does not assume that those tables have equal row counts or equal
sampling rates.

The Chapter 7 data record is written as

~~~math
Z^N
=
\left\{
\left(u(k),y(k)\right):k=1,\ldots,N
\right\}.
~~~

The generated NPZ file contains the principal arrays

```python
data = numpy.load("sensor_fusion_input_output.npz", allow_pickle=False)
U = data["U"]                 # finite input matrix, shape (N, n_u)
U_raw = data["U_raw"]         # same features, NaN where unavailable
Y = data["Y"]                 # [x_local_center, y_local_center], shape (N, 2)
ts = data["ts"]               # synchronized Unix time in milliseconds
point_id = data["point_id"]   # static measurement-point labels
feature_names = data["feature_names"]
```

## Missing measurements

Missing numeric values are retained in `U_raw` as `NaN`. The finite matrix
`U` uses median imputation. Validity and availability features remain explicit,
so an imputed value is not mistaken for a direct sensor measurement.

For a feature vector with missing entries, the construction is conceptually

~~~math
u_j(k)
=
\begin{cases}
u_{j,\mathrm{raw}}(k), & \text{if the feature is available},\\
\widetilde{u}_j, & \text{otherwise},
\end{cases}
~~~

where $\widetilde{u}_j$ is the training-set median for feature $j$. The median
must be computed using the training partition only; otherwise information from
the evaluation data leaks into the fitted model.

## Static prediction model

The first benchmark treats the synchronized measurement vector as an input to
a static multivariable model:

~~~math
\widehat{y}(k\mid\theta)
=
\mathcal{M}\left(u(k),\theta\right).
~~~

The prediction error is

~~~math
\varepsilon(k,\theta)
=
y(k)-\widehat{y}(k\mid\theta).
~~~

For a quadratic position loss, estimate the parameter vector by

~~~math
V_N(\theta)
=
\frac{1}{N}
\sum_{k=1}^{N}
\left\lVert
y(k)-\widehat{y}(k\mid\theta)
\right\rVert_2^2,
~~~

~~~math
\widehat{\theta}_N
=
\underset{\theta\in D_{\mathcal{M}}}{\mathrm{arg\,min}}
\;V_N(\theta).
~~~

If the two position coordinates have different known uncertainties, use a
weighted criterion instead:

~~~math
V_N^{\mathrm{W}}(\theta)
=
\frac{1}{N}
\sum_{k=1}^{N}
\frac{1}{2}
\varepsilon^{\top}(k,\theta)
\Lambda_k^{-1}
\varepsilon(k,\theta),
\qquad
\Lambda_k\succ0.
~~~

The coordinate convention and the weighting matrix must remain fixed when
models are compared.

## Linear baseline

A useful first model is a multivariable linear regression. Let
$\varphi(k)$ be the feature vector after the declared preprocessing step. Then

~~~math
\widehat{y}(k\mid\Theta)
=
\Theta^{\top}\varphi(k)+\mu(k),
~~~

where $\mu(k)$ is a known offset. With $\mu(k)=0$, stack the observations into
a design matrix $\Phi$ and an output matrix $Y$:

~~~math
Y=\Phi\Theta+E.
~~~

When $\Phi$ has full column rank, the least-squares solution is

~~~math
\widehat{\Theta}_{\mathrm{LS}}
=
\left(\Phi^{\top}\Phi\right)^{-1}\Phi^{\top}Y.
~~~

Numerical code should normally solve the least-squares problem with QR or SVD
rather than explicitly forming an inverse. Rank, conditioning, and the
regressor--error relationship should be reported with the estimate.

## Temporal and state-space extension

The static model uses the current synchronized sensor vector only. A temporal
model may use past records while respecting the prediction-time information:

~~~math
\widehat{y}(k\mid\theta)
=
g\left(\theta,Z^{k-1},u(k)\right).
~~~

A state-space extension can be written as

~~~math
x(k+1)
=
A(\theta)x(k)+B(\theta)u(k)+w(k),
~~~

~~~math
y(k)
=
C(\theta)x(k)+D(\theta)u(k)+v(k).
~~~

Here $w(k)$ and $v(k)$ represent process and measurement disturbances. A
Kalman filter can provide the state estimate when the assumed dynamics and
noise covariances are appropriate. The static benchmark should remain as a
baseline so that the value of temporal modeling is measurable.

## Data partition and evaluation

The train, validation, and test partitions are separated by `point_id`, not by
randomly shuffling individual epochs. This prevents repeated observations from
one stationary point from appearing in both training and evaluation records.

For each partition, report:

- the number of unique measurement points and epochs;
- the feature-imputation statistics used by the model;
- the coordinate convention and units;
- the position error in each coordinate;
- the Euclidean position error;
- the criterion value and any output weighting;
- the rank or condition diagnostic for the fitted regression.

For an evaluated estimate $\widehat{y}(k)$, the Euclidean error is

~~~math
e_{\mathrm{pos}}(k)
=
\left\lVert y(k)-\widehat{y}(k)\right\rVert_2.
~~~

Do not interpret a lower training error as evidence of better generalization
without checking the point-separated validation or test record.

## Reproduce the data preparation

Run the commands below from the root of the SysID repository. The setup script
uses an existing local HYMN clone when one is supplied; otherwise it prepares
the upstream dependency and runs the required preprocessing steps.

```bash
conda activate sysid-py312
bash chapters/07-parameter-estimation-methods/sensor-fusion-experiment/scripts/setup_sensor_fusion_experiment.sh
```

To use an existing local clone and skip the upstream pipeline:

```bash
bash chapters/07-parameter-estimation-methods/sensor-fusion-experiment/scripts/setup_sensor_fusion_experiment.sh \
  --hymn-root /path/to/HYMN-dataset \
  --skip-upstream-pipeline
```

The default locations are

```text
external/HYMN-dataset/
datasets/ch07/sensor-fusion/
```

The generated directory contains

```text
datasets/ch07/sensor-fusion/
├── sensor_fusion_input_output.csv
├── sensor_fusion_input_output.npz
├── metadata.json
├── feature_dictionary.csv
├── point_split.csv
└── README.md
```

The raw HYMN files remain outside the SysID repository. Check file size,
license, and redistribution conditions before committing any generated or raw
data.

## Repository links

- [Chapter 7 README](README.md)
- [Chapter 7 concept map](concept-map.md)
- [Chapter 7 glossary](../../../glossary.md)
- [HYMN experiment README](sensor-fusion-experiment/README.md)
- [HYMN dataset repository](https://github.com/TUD-ITVS/HYMN-dataset)
- [HYMN project page](https://paulschwarzbach.github.io/hymn/)
- [HYMN data descriptor](https://doi.org/10.1109/IEEEDATA.2026.3691044)

## Reference

Ljung, L. (1999). *System Identification: Theory for the User*. 2nd edition.
Prentice Hall. Chapter 7, “Parameter Estimation Methods.”
