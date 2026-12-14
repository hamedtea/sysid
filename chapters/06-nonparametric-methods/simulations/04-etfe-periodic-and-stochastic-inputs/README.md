# Simulation 04 - Periodic and Stochastic ETFE Inputs

This experiment illustrates the two cases discussed in Section 6.3. The same
Example 6.1 system is excited by:

- a repeated PRBS whose period divides the record length;
- an independent stochastic binary input.

The periodic input concentrates Fourier energy at its harmonics. The ETFE is
therefore defined at a fixed set of excited frequencies. The stochastic input
excites nearly all positive-frequency bins, but the raw ETFE remains noisy.

## Outputs

- `etfe-periodic-and-stochastic-inputs.png`: input records, input spectra, and
  ETFE errors;
- `results.json`: excited-bin counts and ETFE RMSE values.

## Reproduce

~~~bash
python datasets/ch06/synthetic/etfe-periodic-and-stochastic-inputs/generate_data.py
python chapters/06-nonparametric-time-and-frequency-domain-methods/simulations/04-etfe-periodic-and-stochastic-inputs/run_experiment.py
python chapters/06-nonparametric-time-and-frequency-domain-methods/simulations/04-etfe-periodic-and-stochastic-inputs/test_experiment.py
~~~

