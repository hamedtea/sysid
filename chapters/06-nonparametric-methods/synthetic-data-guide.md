# Chapter 6 Synthetic-Data Guide

The Chapter 6 simulation uses the same separation between reusable data and
experiment code as the earlier chapters. The generator creates an input-output
record; the experiment computes the ETFE and the smoothed transfer estimates.

## Example 6.1 record

The model is

~~~math
y(t)=1.55y(t-1)-0.70y(t-2)+u(t-1)+0.50u(t-2)+e(t),
~~~

with $e(t)\sim\mathcal N(0,1)$ and a binary PRBS input. The transfer function
from $u$ to the noise-free output is

~~~math
G_0(q)=
\frac{q^{-1}+0.5q^{-2}}
{1-1.55q^{-1}+0.70q^{-2}}.
~~~

The denominator poles have magnitude $\sqrt{0.70}\approx0.837$, so the system
is stable. The input is broadband enough to excite the frequency range used in
the ETFE plots.

## Dataset fields

The generated `data.npz` contains:

| Field | Meaning |
|---|---|
| `u` | 1000-sample PRBS input |
| `y` | noisy output from equation (6.67) |
| `e` | retained unit-variance white-noise realization |
| `denominator` | Polynomial coefficients $[1,-1.55,0.70]$ |
| `numerator` | Polynomial coefficients $[0,1,0.50]$ |
| `burn_in` | Number of discarded initial samples |

## PRBS convention

The code uses the seven-bit recurrence with primitive polynomial
$x^7+x^6+1$, initial state `0x7F`, and levels $-1$ and $+1$. The period is
$2^7-1=127$ samples. This is a reproducible PRBS realization, not a claim
about the exact unpublished sequence used in Ljung's printed example.

## Frequency-domain analysis

The raw ETFE is computed using

~~~math
\widehat G_N(e^{\mathrm{i}\omega_k})
=\frac{Y_N(\omega_k)}{U_N(\omega_k)}.
~~~

The smoothed estimates use the lag-window form

~~~math
\widehat G_\gamma(e^{\mathrm{i}\omega})
=
\frac{\sum_{\tau=-\gamma}^{\gamma}
w_\gamma(\tau)\widehat R_{yu}(\tau)e^{-\mathrm{i}\omega\tau}}
{\sum_{\tau=-\gamma}^{\gamma}
w_\gamma(\tau)\widehat R_u(\tau)e^{-\mathrm{i}\omega\tau}}.
~~~

The experiment compares $\gamma=10$, $50$, and $200$. A small value performs
stronger smoothing over frequency; a large value retains more detail but also
more random variation.

## Reproducibility

From the `sysid/` repository root:

~~~bash
python datasets/ch06/synthetic/example-6-1-input-output-signals/generate_data.py
python chapters/06-nonparametric-time-and-frequency-domain-methods/simulations/01-example-6-1-input-output-signals/run_experiment.py
~~~

The generator stores the noise seed and PRBS convention in `metadata.json`.

