# Simulation 10 — Mixed Deterministic and Stochastic Signal

This experiment illustrates the mixed-signal spectrum in equations
(2.69)--(2.73) of Ljung (1999).

## Model

The signal is

```math
s(k)=u(k)+v(k),
```

where $u(k)$ is deterministic and $v(k)$ is an independent filtered
white-noise process:

```math
u(k)=\cos(\omega_0 k+\phi),
\qquad
v(k)=\frac{1}{1-0.7q^{-1}}e(k).
```

The theoretical second-order result is

```math
\Phi_s(\omega)=\Phi_u(\omega)+\Phi_v(\omega),
```

because the deterministic and stochastic components are uncorrelated.
For a finite record, the experiment compares the averaged mixed periodogram
with the finite-record deterministic periodogram plus the theoretical
stochastic spectrum.

## Data and averaging

The deterministic line is selected on the grid of every averaging segment.
The source record is stored separately in
`datasets/ch02/synthetic/mixed-deterministic-stochastic/`.

## Run the experiment

From the repository root:

```text
python datasets/ch02/synthetic/mixed-deterministic-stochastic/generate_data.py
python chapters/02-time-invariant-linear-systems/simulations/10-mixed-deterministic-stochastic/run_experiment.py
python chapters/02-time-invariant-linear-systems/simulations/10-mixed-deterministic-stochastic/test_experiment.py
```

## Results

The figure contains:

1. the deterministic, stochastic, and mixed time-domain signals;
2. the spectral contributions of the two components;
3. the mixed spectrum and its additive prediction;
4. the finite-record residual.

![Mixed deterministic and stochastic signal](figures/mixed-deterministic-stochastic.png)

The numerical results are in
[results.json](results.json). The source data are documented in the
[dataset README](../../../../datasets/ch02/synthetic/mixed-deterministic-stochastic/README.md).
