# Sensor-fusion experiment with the HYMN dataset

This folder is the starting point for the HYMN-based sensor-fusion experiment.
It is intentionally separate from the Chapter 7 theory files. The experiment
uses the HYMN repository as an upstream dependency and does not copy the raw
dataset into this repository.

## Objective

Build a reproducible input--output data set for multivariable system
identification and position estimation:

$$
u(k)=\text{available wireless-sensor measurements at synchronized epoch }k,
$$

$$
y(k)=
\begin{bmatrix}
x_{\mathrm{LOCAL,CENTER}}(p_k)\\
y_{\mathrm{LOCAL,CENTER}}(p_k)
\end{bmatrix}.
$$

Here, the input contains fixed-width range features for BLE, WiFi, and UWB,
summary features for GNSS and 5G NR, and availability indicators. The output
is the reference position of the measurement point in the HYMN local frame.
The initial experiment is static: each recorded epoch is associated with a
stationary measurement point, and the point label is used to obtain its
ground-truth position.

## Upstream data contract

The setup script clones `TUD-ITVS/HYMN-dataset`, installs the preprocessing
dependencies, and runs the upstream preprocessing pipeline only when the
processed files are not already present. HYMN documents the following data
layout:

```text
HYMN-dataset/
├── data/
│   ├── processed/
│   │   ├── csv/{ble,wifi,uwb,nr5g,gnss,merged}.csv
│   │   ├── parquet/*.parquet
│   │   └── pickle/*.pkl
│   └── reference/
│       ├── {anchor_coordinates,point_coordinates,time_reference}.*
├── preprocessing/
└── examples/
```

The `merged` table is treated as the synchronization index. Its `idx_*`
columns point to the matching rows in the technology-specific tables. This is
important: the script does not silently assume that the five files have equal
row counts or equal sampling rates.

## Installation and data preparation

Use Python 3.11 or 3.12. The commands below are intended to be run from the
root of the SysID repository. If the `sysid-py312` Conda environment is
active, the script uses its Python interpreter.

```bash
cd /path/to/sysid
conda activate sysid-py312
bash chapters/07-parameter-estimation-methods/sensor-fusion-experiment/scripts/setup_sensor_fusion_experiment.sh
```

The default locations are:

```text
external/HYMN-dataset/                         cloned upstream repository
datasets/ch07/sensor-fusion/                   generated input--output data
```

To use an existing local clone and skip the upstream pipeline:

```bash
bash chapters/07-parameter-estimation-methods/sensor-fusion-experiment/scripts/setup_sensor_fusion_experiment.sh \
  --hymn-root /path/to/HYMN-dataset \
  --skip-upstream-pipeline
```

The generated directory contains:

```text
datasets/ch07/sensor-fusion/
├── sensor_fusion_input_output.csv
├── sensor_fusion_input_output.npz
├── metadata.json
├── feature_dictionary.csv
├── point_split.csv
└── README.md
```

The raw HYMN files remain outside the SysID repository. Do not commit the
raw dataset or generated files until their size and the applicable data
license have been checked.

## Input construction

The generated feature vector is finite and fixed-width. For each technology,
the script creates the following groups:

| Source | Input features |
| --- | --- |
| BLE, WiFi, UWB | One range feature per observed anchor, one validity flag per anchor, and range summary statistics |
| 5G NR | Local position components when present, SNR summary statistics, and availability |
| GNSS | Pseudorange, carrier-to-noise, and Doppler summary statistics, plus availability |
| All sources | Technology-availability indicators |

Missing numeric values are retained in `U_raw` inside the NPZ file and are
median-imputed in `U`. Validity and availability features remain explicit so
the imputation is not mistaken for a measurement.

The principal arrays are:

```python
data = numpy.load("sensor_fusion_input_output.npz", allow_pickle=False)
U = data["U"]                 # finite input matrix, shape (N, n_u)
U_raw = data["U_raw"]         # same features, NaN where unavailable
Y = data["Y"]                 # [x_local_center, y_local_center], shape (N, 2)
ts = data["ts"]               # synchronized Unix time in milliseconds
point_id = data["point_id"]   # static measurement-point labels
feature_names = data["feature_names"]
```

## First Ljung-style model

The first benchmark treats the synchronized measurement vector as an input to
a static multivariable model:

$$
\hat y(k)=\mathcal M\bigl(u(k),\theta\bigr),
\qquad
\hat\theta_N=\arg\min_\theta\frac{1}{N}
\sum_{k=1}^{N}\lVert y(k)-\hat y(k\mid\theta)\rVert_2^2.
$$

This is the static starting point. Later experiments can add temporal memory,
for example an ARX-style predictor with delayed sensor features and delayed
position estimates, or a state-space model with asynchronous measurement
updates. The first train/test split is by `point_id`, not by randomly shuffling
individual epochs, so repeated observations from one static point do not leak
into both partitions.

## Fork and owner notification

The code does not silently create a GitHub fork or send a message using your
account. Those are authenticated external actions. It prepares the message and
provides an optional GitHub CLI command:

```bash
gh auth login
gh repo fork TUD-ITVS/HYMN-dataset --clone --remote
```

After the fork exists, generate a notification draft and, if desired, create
an issue in the upstream repository:

```bash
python chapters/07-parameter-estimation-methods/sensor-fusion-experiment/scripts/prepare_owner_notification.py \
  --fork-url https://github.com/<your-user>/HYMN-dataset \
  --output chapters/07-parameter-estimation-methods/sensor-fusion-experiment/owner-notification.md

FORK_URL=https://github.com/<your-user>/HYMN-dataset \
bash chapters/07-parameter-estimation-methods/sensor-fusion-experiment/scripts/notify_hymn_owner.sh
```

The notification script is a dry run unless `SEND=1` is supplied. This keeps
the external communication under your control.

## Scientific provenance

The upstream repository contains the processed measurements, reference data,
and preprocessing tools. Cite the HYMN data descriptor and follow the code
and data licenses stated by the upstream project when publishing results.

- [HYMN dataset repository](https://github.com/TUD-ITVS/HYMN-dataset)
- [HYMN project page](https://paulschwarzbach.github.io/hymn/)
- [HYMN data descriptor](https://doi.org/10.1109/IEEEDATA.2026.3691044)

