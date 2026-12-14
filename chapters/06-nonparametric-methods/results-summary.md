# Chapter 6 - Simulation Results

This page summarizes the generated 1000-sample PRBS input-output experiment.
The system is equation (6.67):

~~~math
y(t)-1.55y(t-1)+0.70y(t-2)
=u(t-1)+0.50u(t-2)+e(t),
~~~

with unit-variance white noise. The raw ETFE follows equation (6.81), and the
smoothed estimates use equations (6.46), (6.55), and (6.82).

## Input-output record

| Quantity | Value |
|---|---:|
| Retained samples | 1000 |
| Burn-in samples | 200 |
| Input mean | 0.014000 |
| Input RMS | 1.000000 |
| Output mean | 0.406036 |
| Output RMS | 6.032029 |
| Positive frequency bins | 499 |
| ETFE valid-bin fraction | 1.000000 |

The input-output record is shown in
[the time-domain figure](simulations/01-example-6-1-input-output-signals/figures/example-6-1-input-output.png).

## ETFE and Parzen smoothing

The complex and magnitude RMSE values compare each estimate with the known
noise-free transfer function

~~~math
G_0(q)=
\frac{q^{-1}+0.5q^{-2}}
{1-1.55q^{-1}+0.70q^{-2}}.
~~~

| Estimate | Complex RMSE | Magnitude RMSE |
|---|---:|---:|
| Raw ETFE | 15.378229 | 13.158749 |
| Parzen, $\gamma=10$ | 2.873936 | 2.429957 |
| Parzen, $\gamma=50$ | 0.822542 | 0.520695 |
| Parzen, $\gamma=200$ | 1.251295 | 0.902486 |

The raw ETFE has a much larger error because it divides noisy output Fourier
coefficients by individual input Fourier coefficients. Smoothing neighboring
frequencies reduces this variance. For this particular realization,
$\gamma=50$ gives the smallest RMSE; this is an empirical result for one
record, not a universal optimal window size.

The full comparison of raw and smoothed amplitude and phase is shown in
[the frequency-domain figure](simulations/01-example-6-1-input-output-signals/figures/example-6-1-etfe-and-smoothed-estimates.png).

## Interpretation

The results illustrate the central message of Section 6.4:

- the raw ETFE is direct and asymptotically unbiased under the assumptions of
  Lemma 6.1, but it is visibly erratic;
- a Parzen window uses smoothness of the true transfer function to reduce
  variance;
- increasing $\gamma$ narrows the effective frequency window, so finer details
  and random fluctuations reappear;
- no numerical equality with the printed Figures 6.2-6.4 is expected because
  the book does not publish its exact PRBS phase or noise realization.

## Files

- [Experiment README](simulations/01-example-6-1-input-output-signals/README.md)
- [Runner](simulations/01-example-6-1-input-output-signals/run_experiment.py)
- [Tests](simulations/01-example-6-1-input-output-signals/test_experiment.py)
- [Machine-readable results](simulations/01-example-6-1-input-output-signals/results.json)
- [Dataset README](../../datasets/ch06/synthetic/example-6-1-input-output-signals/README.md)

## Section 6.1 - Transient and correlation analysis

Using the same system, the pulse, step-difference, and white-input
cross-correlation estimates give the following impulse-response RMSE values
over lags $0$ through $40$:

| Estimate | RMSE |
|---|---:|
| Pulse | 2.681282 |
| Step difference | 1.285292 |
| White-input correlation | 0.171791 |

The correlation method is most accurate for this record because it averages
many independent input-output products instead of relying on one noisy
transient. See the [Section 6.1 experiment](simulations/02-transient-and-correlation-analysis/README.md).

## Section 6.2 - Sine-wave frequency response

Projection of noisy cosine responses onto sine and cosine components gives:

| Diagnostic | Value |
|---|---:|
| Magnitude RMSE | 0.467199 |
| Phase RMSE | 0.037313 rad |

The [sine-wave figure](simulations/03-sine-wave-frequency-response/figures/sine-wave-frequency-response.png)
shows that the estimated points follow the true gain and phase curves.

## Section 6.3 - Periodic versus stochastic ETFE

The periodic record contains eight periods of a 127-sample PRBS, so the
positive-frequency ETFE is defined at 63 of 507 bins. The stochastic binary
input is excited at all 507 positive-frequency bins.

| Input | Valid ETFE bins | Valid fraction | Complex ETFE RMSE |
|---|---:|---:|---:|
| Periodic PRBS | 63 | 0.124260 | 1.612266 |
| Stochastic binary | 507 | 1.000000 | 7.825386 |

The periodic input concentrates information at known harmonics; the stochastic
input supplies more frequency locations but leaves the unsmoothed ETFE highly
variable. See the [Section 6.3 experiment](simulations/04-etfe-periodic-and-stochastic-inputs/README.md).

## Section 6.4 - Table 6.1 window comparison

At the common value $\gamma=50$, the three Table 6.1 windows produce:

| Window | Complex RMSE | Magnitude RMSE |
|---|---:|---:|
| Bartlett | 0.633032 | 0.430338 |
| Parzen | 0.599056 | 0.390973 |
| Hamming | 0.611048 | 0.455338 |

For this record, Parzen has the smallest magnitude RMSE. The difference is
record-dependent; the important theoretical point is that all three windows
trade frequency resolution against variance differently. The
[window-comparison figure](simulations/05-spectral-analysis-window-comparison/figures/spectral-analysis-window-comparison.png)
shows both the lag-window shapes and the resulting transfer estimates.

## Section 6.5 - Disturbance spectrum and coherency

Because $e(t)$ enters the difference equation, the additive output disturbance
is $v(t)=A^{-1}(q)e(t)$ and has the nonflat spectrum
$\Phi_v(\omega)=|A(e^{\mathrm{i}\omega})|^{-2}$.

| Diagnostic | Value |
|---|---:|
| Residual RMSE against known $v(t)$ | 0.921084 |
| Residual correlation with known $v(t)$ | 0.965955 |
| Mean estimated residual spectrum | 12.549507 |
| Mean true disturbance spectrum | 11.602598 |
| Residual-spectrum RMSE | 5.008670 |
| Mean coherency | 0.430069 |

The residual is strongly correlated with the known output disturbance, while
finite-record and transfer-estimation error remain visible in the spectrum.
See the [Section 6.5 experiment](simulations/06-disturbance-spectrum-and-coherency/README.md).

