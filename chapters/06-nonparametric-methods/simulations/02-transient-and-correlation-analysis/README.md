# Simulation 02 - Transient and Correlation Analysis

This experiment uses the Example 6.1 system to implement Section 6.1:

- a pulse estimates the impulse response directly;
- a step estimates it through consecutive output differences;
- an independent white-noise input estimates it through cross-correlation.

The main relations are equations (6.2)-(6.11). For white input,

~~~math
\widehat g(k)=\frac{\widehat R_{yu}(k)}{\widehat R_u(0)}.
~~~

## Outputs

- `transient-and-correlation-analysis.png`: pulse, step, correlation, and
  white-input results;
- `results.json`: RMSE and excitation diagnostics.

## Reproduce

~~~bash
python datasets/ch06/synthetic/transient-and-correlation-analysis/generate_data.py
python chapters/06-nonparametric-time-and-frequency-domain-methods/simulations/02-transient-and-correlation-analysis/run_experiment.py
python chapters/06-nonparametric-time-and-frequency-domain-methods/simulations/02-transient-and-correlation-analysis/test_experiment.py
~~~

