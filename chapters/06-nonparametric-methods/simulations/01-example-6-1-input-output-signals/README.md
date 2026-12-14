# Simulation 01 - Ljung Example 6.1 Input-Output Signals

This experiment implements Example 6.1 from Chapter 6. The simulated system
is equation (6.67):

~~~math
y(t)-1.55y(t-1)+0.70y(t-2)
=u(t-1)+0.50u(t-2)+e(t).
~~~

The input is a seven-bit maximal-length PRBS, the innovation is white noise
with variance one, and the retained record contains 1000 samples.

## Calculations

The raw empirical transfer-function estimate is

~~~math
\widehat G_N(e^{\mathrm{i}\omega})
=\frac{Y_N(\omega)}{U_N(\omega)}.
~~~

The smoothed estimate uses equation (6.46), evaluated through the equivalent
Parzen lag-window form in equation (6.55):

~~~math
\widehat G_\gamma(e^{\mathrm{i}\omega})
=
\frac{\widehat\Phi_{yu,\gamma}(\omega)}
{\widehat\Phi_{u,\gamma}(\omega)}.
~~~

The code compares $\gamma=10$, $50$, and $200$. Small $\gamma$ gives stronger
smoothing and lower variance; large $\gamma$ gives a narrower frequency window,
lower smoothing bias, and more visible random variation.

## Outputs

- `example-6-1-input-output.png`: PRBS input and noisy output;
- `example-6-1-etfe-and-smoothed-estimates.png`: raw ETFE and smoothed
  amplitude and phase estimates compared with the true transfer function;
- `results.json`: numerical diagnostics for all estimates.

## Reproduce

From the `sysid/` repository root:

~~~bash
python datasets/ch06/synthetic/example-6-1-input-output-signals/generate_data.py
python chapters/06-nonparametric-time-and-frequency-domain-methods/simulations/01-example-6-1-input-output-signals/run_experiment.py
python chapters/06-nonparametric-time-and-frequency-domain-methods/simulations/01-example-6-1-input-output-signals/test_experiment.py
~~~

The exact PRBS phase and noise realization used in the book are not published,
so the repository result should be compared with Figures 6.2-6.4 by method and
qualitative behavior rather than by pixel or sample equality.

