# Chapter 3 — Simulation, Prediction, and Control: Experiment Results Summary

## Overview

| Simulation | Folder | Samples ($N$) | Key Parameters | Primary Verification Result |
| :--- | :--- | :---: | :--- | :--- |
| 01 — Model Simulation | `01-model-simulation` | 4096 | $T = 1.0$, burn-in $= 1000$, seed $= 2026$ | Output decomposition error $= 4.44 \times 10^{-16}$ |
| 02 — Inverse Filter & Innovation | `02-inverse-filter-and-innovation` | 512 | Pole $= 0.7$, non-min-phase zero $= 1.2$ | Min-phase recovery RMSE $= 4.40 \times 10^{-17}$; non-min-phase diverges ($2.73 \times 10^{34}$) |
| 03 — One-Step Prediction | `03-one-step-prediction` | 4096 | Noise pole $= 0.7$, causality index $= 300$ | Innovation identity max error $= 7.77 \times 10^{-16}$; causality diff $= 0.0$ |
| 04 — $k$-Step Prediction | `04-k-step-prediction` | 4096 | Horizons $k \in \{1, 2, 5, 10\}$, pole $= 0.7$, $\lambda = 0.25$ | Error variance monotonically increases with $k$; future innovation error $= 6.66 \times 10^{-16}$ |
| 05 — Observer Family | `05-observer-family` | 4096 | $\rho \in \{0.0, 0.4, 0.7, 0.9\}$ | Minimum steady-state error variance ($0.2492$) achieved at optimal $\rho = 0.7$ |

---

## Simulation 01: Model Simulation (`01-model-simulation`)

* **Artifacts:**
  * Figure: `chapters/03-simulation-prediction-control/simulations/01-model-simulation/figures/model-simulation.png`
  * Dataset: `datasets/ch03/synthetic/model-simulation`
* **Configuration:** $N = 4096$, $T = 1.0$, $N_{\mathrm{burn}} = 1000$, $\text{seed} = 2026$.

| Metric | Empirical Value | Theoretical / Reference | Relative / Max Error |
| :--- | :---: | :---: | :---: |
| Input RMS | `0.595171` | — | — |
| Innovation Variance ($\hat{\lambda}$) | `0.247904` | `0.250000` | `0.008384` (0.84%) |
| Disturbance Variance ($\mathrm{Var}(v)$) | `0.481174` | — | — |
| Clean Output Variance ($\mathrm{Var}(y_0)$) | `1.294104` | — | — |
| Measured Output Variance ($\mathrm{Var}(y)$) | `1.687717` | — | — |
| Max Output Decomposition Error ($\|y - (y_0 + v)\|_\infty$) | `4.440892e-16` | `0.0` | Machine precision |

* **Takeaway:** Additive signal decomposition $y(t) = y_0(t) + v(t)$ holds to machine precision, and sample innovation variance matches the theoretical value ($\lambda = 0.25$) within 0.84%.

---

## Simulation 02: Inverse Filter and Innovation (`02-inverse-filter-and-innovation`)

* **Artifacts:**
  * Figure: `chapters/03-simulation-prediction-control/simulations/02-inverse-filter-and-innovation/figures/inverse-filter-and-innovation.png`
  * Dataset: `datasets/ch03/synthetic/inverse-filter-and-innovation`
* **Configuration:** $N = 512$, noise pole $= 0.7$, non-minimum-phase zero $= 1.2$, finite-record inverse evaluation starting at index $1$.

| Metric | Value | Notes |
| :--- | :---: | :--- |
| Minimum-Phase Filter Equation Max Abs Error | `0.0` | Exact forward filtering |
| Non-Minimum-Phase Filter Equation Max Abs Error | `0.0` | Exact forward filtering |
| Minimum-Phase Innovation Recovery Max Abs Error | `2.220446e-16` | Stable causal inversion |
| Minimum-Phase Innovation Recovery RMSE | `4.395026e-17` | Machine precision |
| Stored Full-Record Recovery Max Abs Error | `2.220446e-16` | Machine precision |
| Non-Minimum-Phase Recovered Final Abs Value | `2.728989e+34` | Unstable causal inverse ($|z| = 1.2 > 1$) |
| Non-Minimum-Phase Growth Factor | `5.828349e+34` | Exponential blow-up confirmed |

* **Takeaway:** When $H(z)$ is minimum-phase, causal inversion $H^{-1}(q)v(t)$ recovers the underlying white-noise innovation $e(t)$ to machine precision. When a zero lies outside the unit circle ($z = 1.2$), causal inversion becomes unstable and diverges exponentially.

---

## Simulation 03: One-Step-Ahead Prediction (`03-one-step-prediction`)

* **Artifacts:**
  * Figure: `chapters/03-simulation-prediction-control/simulations/03-one-step-prediction/figures/one-step-prediction.png`
  * Dataset: `datasets/ch03/synthetic/one-step-prediction`
* **Configuration:** $N = 4096$, noise pole $= 0.7$, causality check index $= 300$.

| Verification Metric | Value | Expected / Interpretation |
| :--- | :---: | :--- |
| Innovation Identity Max Abs Error ($\|\varepsilon(t) - e(t)\|_\infty$) | `7.771561e-16` | $\approx 0$ (prediction error equals innovation) |
| Innovation Identity RMSE | `1.214062e-16` | Machine precision |
| Prediction Error Variance ($\mathrm{Var}(\varepsilon)$) | `0.247954` | Matches innovation variance |
| Innovation Variance ($\mathrm{Var}(e)$) | `0.247954` | $\approx \lambda = 0.25$ |
| Error–Past Output Correlation | `-0.015387` | $\approx 0$ (orthogonality principle holds) |
| Future-Output Causality Difference | `0.0` | Strictly causal predictor |

* **Takeaway:** The optimal one-step-ahead predictor $\hat{y}(t \mid t-1)$ produces prediction errors identical to the true innovations $e(t)$, uncorrelated with past outputs, and unaffected by future outputs.

---

## Simulation 04: $k$-Step-Ahead Prediction (`04-k-step-prediction`)

* **Artifacts:**
  * Figure: `chapters/03-simulation-prediction-control/simulations/04-k-step-prediction/figures/k-step-prediction.png`
  * Dataset: `datasets/ch03/synthetic/k-step-prediction`
* **Configuration:** $N = 4096$, horizons $k \in \{1, 2, 5, 10\}$, noise pole $= 0.7$, $\lambda = 0.25$.

| Horizon ($k$) | Empirical Error Variance | Theoretical Error Variance | Relative Variance Error |
| :---: | :---: | :---: | :---: |
| `1` | `0.249198` | `0.250000` | `0.003206` (0.32%) |
| `2` | `0.373506` | `0.372500` | `0.002701` (0.27%) |
| `5` | `0.469913` | `0.476349` | `0.013512` (1.35%) |
| `10` | `0.484794` | `0.489805` | `0.010231` (1.02%) |

* **Additional Checks:**
  * Future innovation identity max abs error: `6.661338e-16`
  * Variance increases monotonically with horizon $k$: `true`
* **Takeaway:** Multi-step prediction error variance $\sum_{j=0}^{k-1} h^2(j)\lambda$ grows monotonically with $k$ and converges toward the unconditional disturbance variance $\lambda / (1 - 0.7^2) \approx 0.4902$, matching theoretical predictions within 1.4% across all tested horizons.

---

## Simulation 05: Observer Family (`05-observer-family`)

* **Artifacts:**
  * Figure: `chapters/03-simulation-prediction-control/simulations/05-observer-family/figures/observer-family.png`
  * Dataset: `datasets/ch03/synthetic/observer-family`
* **Configuration:** $N = 4096$, observer parameter $\rho \in \{0.0, 0.4, 0.7, 0.9\}$.

### Transient & Implementation Equivalence

| Metric | Value | Notes |
| :--- | :---: | :--- |
| Convolution Initial RMS | `0.128599` | Initial transient due to unknown initial state |
| Convolution Tail RMS | `1.513506e-16` | Transient decays completely to zero |
| Recursive RMS After Transient | `0.417652` | Steady-state recursive observer error |
| Family Error Filter Identity Max Abs Error | `1.110223e-15` | Exact equivalence between observer forms |
| Convolution Tail Smaller Than Initial | `true` | Asymptotic stability verified |

### Parameter Sweep Across Observer Family $W_\rho$

| Observer Parameter ($\rho$) | Error Variance After Transient | Error RMS After Transient | Initial Condition RMS |
| :---: | :---: | :---: | :---: |
| `0.0` | `0.484182` | `0.696145` | `0.128599` |
| `0.4` | `0.291795` | `0.540325` | `0.128599` |
| `0.7` (Optimal) | `0.249166` | `0.499203` | `0.128599` |
| `0.9` | `0.269156` | `0.518806` | `0.128599` |

* **Takeaway:** Initial condition effects vanish asymptotically (`1.51e-16` tail RMS), and sweeping $\rho$ confirms that matching the observer pole to the true noise model pole ($\rho = 0.7$) minimizes steady-state prediction error variance (`0.249166`, matching the innovation variance $\lambda = 0.25$).