# HYMN Sensor-Fusion Scenario for Chapter 7

## Scenario statement

We use the HYMN multi-technology positioning dataset to estimate a tag's local
position from heterogeneous wireless and satellite measurements. The target is
not a wireless channel impulse response in this first experiment. The target is
the surveyed position associated with each HYMN observation or stationary
measurement window.

The sensor-fusion question is:

> Given the measurements available from GNSS/GPS, Bluetooth Low Energy, WiFi,
> and UWB, which parameterized prediction model gives the smallest error on
> reference locations that were not used for fitting?

The experiment follows Ljung's Chapter 7 approach: choose a model structure,
estimate its parameters from a data record, calculate prediction errors, and
compare candidate structures using a stated criterion.

## Dataset references

HYMN is a multi-technology positioning dataset containing GNSS, BLE, WiFi, UWB,
5G NR, processed measurements, reference data, timestamps, and ground-truth
information. The first experiment uses four core sensor groups; 5G NR can be
added as a later input block.

Use the following sources when downloading or citing the data:

1. [HYMN project page](https://paulschwarzbach.github.io/hymn/)
2. [Official HYMN dataset repository](https://github.com/TUD-ITVS/HYMN-dataset)
3. [Processed-data README and data dictionary](https://github.com/TUD-ITVS/HYMN-dataset/blob/main/data/processed/README.md)
4. [Reference-data documentation](https://github.com/TUD-ITVS/HYMN-dataset/tree/main/data/reference)
5. [Archived HYMN dataset, Zenodo DOI 10.5281/zenodo.17979434](https://doi.org/10.5281/zenodo.17979434)
6. [HYMN descriptor paper, DOI 10.1109/IEEEDATA.2026.3691044](https://doi.org/10.1109/IEEEDATA.2026.3691044)
7. [HYMN descriptor preprint](https://arxiv.org/abs/2604.20349)

The dataset repository should be treated as the source of truth for file names,
column definitions, coordinate conventions, licenses, and release versions.

## Model boundary

The identified mapping is from sensor features to surveyed position.

### Inputs

Let $m$ be the total number of selected sensor features. Define

$$
u_k=
\begin{bmatrix}
\phi_{\mathrm{GNSS},k}\\
\phi_{\mathrm{BLE},k}\\
\phi_{\mathrm{WiFi},k}\\
\phi_{\mathrm{UWB},k}
\end{bmatrix}
\in\mathbb{R}^{m}.
$$

The feature blocks may contain measurements such as:

- GNSS/GPS pseudorange, Doppler, carrier-to-noise indicators, or processed
  position features;
- BLE range, RSSI, SNR, anchor identity, and quality indicators;
- WiFi range, RSSI, SNR, access-point identity, and quality indicators;
- UWB range, anchor identity, and quality indicators.

The exact fields must be selected from the released HYMN data dictionary. The
model should also preserve whether a feature is unavailable:

$$
u_k^{\mathrm{aug}}
=
\begin{bmatrix}
u_k\\
m_k\\
\Delta_k
\end{bmatrix},
$$

where $m_k$ is an availability mask and $\Delta_k$ records the age of the most
recent measurement from each sensor group.

### Output

The output is the local surveyed position:

$$
y_k=p_{\mathrm{GT},k}
=
\begin{bmatrix}
X_{\mathrm{GT},k}\\
Y_{\mathrm{GT},k}\\
Z_{\mathrm{GT},k}
\end{bmatrix}
\in\mathbb{R}^{3}.
$$

If the experiment is intentionally two-dimensional, use only the local $X$ and
$Y$ components and set the output dimension to $p=2$.

Ground truth is used only as the identification output and validation target.
It must not be included in $u_k$.

## Scenario block diagram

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
    A["GNSS/GPS"]
    B["Bluetooth"]
    C["WiFi"]
    D["UWB"]
    E["Time and coordinate alignment"]
    F["Feature vector u_k"]
    G["Parameterized model M(theta)"]
    H["Estimated position p-hat_k"]
    I["Surveyed ground truth p_GT,k"]
    J["Prediction error"]
    K["PEM and validation"]

    A --> E
    B --> E
    C --> E
    D --> E
    E --> F
    F --> G
    G --> H
    H --> J
    I --> J
    J --> K
~~~

## General Ljung model

For candidate structure $\mathcal{M}_i$, let

$$
\mathcal{M}_i:
D_{\mathcal M_i}\ni\theta_i
\longmapsto
\mathcal{M}_i(\theta_i).
$$

For a multivariable linear predictor,

$$
\widehat y_k(\theta_i)
=
W_{u,i}(q,\theta_i)u_k
+W_{y,i}(q,\theta_i)y_k,
$$

with

$$
W_{u,i}(q,\theta_i)\in\mathbb{R}^{3\times m},
\qquad
W_{y,i}(q,\theta_i)\in\mathbb{R}^{3\times3}.
$$

For one-step prediction, $W_y$ is strictly causal and therefore uses only
previously available output samples. The compact expression does not mean that
the current ground-truth position is supplied to the deployed estimator.

When the predictor is derived from the underlying system description,

$$
y_k=G(q,\theta_i)u_k+H(q,\theta_i)e_k,
$$

where $G$ is a $3\times m$ transfer-function matrix and $H$ is a $3\times3$
noise-model matrix. Then

$$
W_u=H^{-1}G,
\qquad
W_y=I_3-H^{-1}.
$$

This notation provides a common framework for comparing static regression,
FIR, OE, ARX/ARMAX, Box–Jenkins, and state-space innovations models.

## Static baseline

Because the initial HYMN experiment is based on stationary measurement points,
the first model should not invent dynamics by treating the order of point_id as
a physical trajectory. Aggregate each dwell or measurement window into one
sample $k$ and fit

$$
\phi_k=
\begin{bmatrix}
1\\
u_k
\end{bmatrix},
\qquad
\widehat p_k=\Theta^\mathsf{T}\phi_k.
$$

With $Y$ containing position rows and $\Phi$ containing regressor rows,

$$
Y=\Phi\Theta+E.
$$

The least-squares estimate is

$$
\widehat\Theta_{\mathrm{LS}}
=
(\Phi^\mathsf{T}\Phi)^{-1}\Phi^\mathsf{T}Y,
$$

or a numerically stable QR/SVD equivalent when the design matrix is poorly
conditioned.

## Prediction-error criterion

For every candidate model,

$$
\varepsilon_k(\theta_i)
=
p_{\mathrm{GT},k}-\widehat p_k(\theta_i).
$$

The Chapter 7 criterion is

$$
V_N(\theta_i)
=
\frac{1}{N}
\sum_{k=1}^{N}
\ell\!\left(L(q)\varepsilon_k(\theta_i)\right).
$$

For a position vector,

$$
\ell(\varepsilon)
=
\frac12\varepsilon^\mathsf{T}\Lambda^{-1}\varepsilon,
\qquad
\Lambda\succ0.
$$

The parameter estimate is

$$
\widehat\theta_{i,N}
=
\underset{\theta_i\in D_{\mathcal M_i}}{\operatorname{arg\,min}}
V_N(\theta_i).
$$

The same loss weighting must be used for all candidate structures.

## Time and synchronization treatment

HYMN records retain technology-specific timestamps and availability. The first
static experiment will use an explicit aggregation window rather than assuming
that the raw streams are sampled at one common rate.

For each window, store:

- the window reference time;
- aggregated sensor features;
- a sensor availability mask;
- the time since the most recent observation for each technology;
- the associated measurement_id and point_id;
- the surveyed ground-truth position;
- the coordinate-frame and preprocessing metadata.

This makes the fusion operation reproducible and prevents missing observations
from being confused with zero-valued measurements.

## Validation design

The main split is spatial:

1. assign complete reference points or spatial regions to training and test
   sets;
2. fit parameters using training points only;
3. evaluate prediction errors on held-out points;
4. repeat with several spatial folds if the sample count permits.

Random row splits are not the primary result because repeated observations from
one stationary point can leak its location into both partitions.

Report at least:

- horizontal position RMSE;
- three-dimensional position RMSE when $Z$ is modeled;
- median and 95th-percentile Euclidean error;
- component-wise residual bias and covariance;
- error by indoor, transition, and outdoor condition;
- error by sensor availability pattern.

## Candidate-model roadmap

The comparison can proceed in this order:

1. static MIMO least-squares regression;
2. static regression with availability and measurement-age features;
3. MIMO FIR after a justified fusion grid is defined;
4. OE and noise-model extensions;
5. ARX/ARMAX as diagnostic predictor structures;
6. state-space innovations models for sequential fusion and missing data.

An ARX model using lagged ground-truth positions is not automatically a valid
deployment model. Ground truth is available during training but not during
operation. Such a model should therefore be labeled a diagnostic benchmark
unless its feedback terms are replaced by past fused estimates or an internal
state.

## Research questions

The initial experiment will answer:

1. Does combining technologies reduce spatial prediction error compared with
   each technology alone?
2. Which sensor features are useful when the platform is indoors, outdoors, or
   near the transition boundary?
3. Does explicit availability and measurement age improve generalization?
4. Which parameterized structure gives the best spatially held-out prediction?
5. Are the residuals consistent with the assumptions used by the selected
   criterion?

## References

- Ljung, L. (1999). *System Identification: Theory for the User*. Second
  edition. Prentice Hall. Chapter 7, Sections 7.1–7.3.
- [HYMN official dataset repository](https://github.com/TUD-ITVS/HYMN-dataset)
- [HYMN project page](https://paulschwarzbach.github.io/hymn/)
- [HYMN dataset archive](https://doi.org/10.5281/zenodo.17979434)
- [HYMN data descriptor](https://doi.org/10.1109/IEEEDATA.2026.3691044)
- [HYMN descriptor preprint](https://arxiv.org/abs/2604.20349)
