# Simulation 03 - Sine-Wave Frequency Response

This experiment implements Section 6.2 using the Example 6.1 system and noisy
cosine inputs at five frequencies. The output is projected onto cosine and sine
components to estimate gain and phase, as in equations (6.12)-(6.18).

For an input $u(t)=\cos(\omega t)$, the estimated output coefficients give

~~~math
\widehat G(e^{\mathrm{i}\omega})
=\widehat c_\cos-\mathrm{i}\widehat c_\sin.
~~~

## Outputs

- `sine-wave-frequency-response.png`: estimated and true gain and phase;
- `results.json`: magnitude and phase errors for every test frequency.

## Reproduce

~~~bash
python datasets/ch06/synthetic/sine-wave-frequency-response/generate_data.py
python chapters/06-nonparametric-time-and-frequency-domain-methods/simulations/03-sine-wave-frequency-response/run_experiment.py
python chapters/06-nonparametric-time-and-frequency-domain-methods/simulations/03-sine-wave-frequency-response/test_experiment.py
~~~

