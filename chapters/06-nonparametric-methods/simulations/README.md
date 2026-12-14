# Chapter 6 Simulations

These simulations implement the nonparametric input-output methods in Chapter
6 of Ljung (1999). Reusable data are stored under `datasets/ch06/`.

## Experiments

| Folder | Focus | Equations |
|---|---|---|
| 01-example-6-1-input-output-signals | PRBS input, noisy output, ETFE, and Parzen-smoothed transfer estimates | (6.24), (6.46), (6.55), (6.67), (6.81)-(6.82) |
| 02-transient-and-correlation-analysis | Pulse, step, and white-noise correlation analysis | (6.2)-(6.11) |
| 03-sine-wave-frequency-response | Gain and phase from sine-wave testing | (6.12)-(6.23) |
| 04-etfe-periodic-and-stochastic-inputs | Periodic versus stochastic ETFE behavior | (6.24)-(6.37) |
| 05-spectral-analysis-window-comparison | Bartlett, Parzen, and Hamming windows from Table 6.1 | (6.38)-(6.66), Table 6.1 |
| 06-disturbance-spectrum-and-coherency | Residual spectrum and coherency | (6.72)-(6.83) |

The numerical outcomes are collected in the chapter's
[results summary](../results-summary.md).

Every experiment contains:

~~~text
README.md
run_experiment.py
test_experiment.py
figures/
results.json
~~~

## Reproduce Example 6.1

From the `sysid/` repository root:

~~~bash
python datasets/ch06/synthetic/example-6-1-input-output-signals/generate_data.py
python chapters/06-nonparametric-time-and-frequency-domain-methods/simulations/01-example-6-1-input-output-signals/run_experiment.py
python chapters/06-nonparametric-time-and-frequency-domain-methods/simulations/01-example-6-1-input-output-signals/test_experiment.py

python datasets/ch06/synthetic/transient-and-correlation-analysis/generate_data.py
python chapters/06-nonparametric-time-and-frequency-domain-methods/simulations/02-transient-and-correlation-analysis/run_experiment.py
python chapters/06-nonparametric-time-and-frequency-domain-methods/simulations/02-transient-and-correlation-analysis/test_experiment.py

python datasets/ch06/synthetic/sine-wave-frequency-response/generate_data.py
python chapters/06-nonparametric-time-and-frequency-domain-methods/simulations/03-sine-wave-frequency-response/run_experiment.py
python chapters/06-nonparametric-time-and-frequency-domain-methods/simulations/03-sine-wave-frequency-response/test_experiment.py

python datasets/ch06/synthetic/etfe-periodic-and-stochastic-inputs/generate_data.py
python chapters/06-nonparametric-time-and-frequency-domain-methods/simulations/04-etfe-periodic-and-stochastic-inputs/run_experiment.py
python chapters/06-nonparametric-time-and-frequency-domain-methods/simulations/04-etfe-periodic-and-stochastic-inputs/test_experiment.py

python datasets/ch06/synthetic/spectral-analysis-window-comparison/generate_data.py
python chapters/06-nonparametric-time-and-frequency-domain-methods/simulations/05-spectral-analysis-window-comparison/run_experiment.py
python chapters/06-nonparametric-time-and-frequency-domain-methods/simulations/05-spectral-analysis-window-comparison/test_experiment.py

python datasets/ch06/synthetic/disturbance-spectrum-and-coherency/generate_data.py
python chapters/06-nonparametric-time-and-frequency-domain-methods/simulations/06-disturbance-spectrum-and-coherency/run_experiment.py
python chapters/06-nonparametric-time-and-frequency-domain-methods/simulations/06-disturbance-spectrum-and-coherency/test_experiment.py
~~~

The test checks the PRBS period, the difference equation, the Parzen-window
properties, and the finiteness of the ETFE and smoothed estimates.

