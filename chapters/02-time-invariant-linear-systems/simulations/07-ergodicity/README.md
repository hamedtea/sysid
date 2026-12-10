# Simulation 07 — Ergodicity

This experiment illustrates Theorem 2.3 and equations (2.86)--(2.87) of
Ljung (1999). It compares time averages from one realization with the
ensemble covariance of the process.

## Model

The stochastic component is filtered white noise:

```math
s(k)=v(k)=\frac{1}{1-0.7q^{-1}}e(k),
\qquad
\operatorname{var}(e(k))=0.25.
```

The theoretical covariance is

```math
R_v(\tau)
=
\frac{0.25}{1-0.7^2}(0.7)^{\lvert\tau\rvert}.
```

For increasing record lengths $N$, the experiment computes

```math
\widehat{R}_N(\tau)
=
\frac{1}{N}
\sum_{k=1}^{N}s(k)s(k-\tau)
```

and compares it with $R_v(\tau)$.

## Run the experiment

From the repository root:

```text
python datasets/ch02/synthetic/ergodicity/generate_data.py
python chapters/02-time-invariant-linear-systems/simulations/07-ergodicity/run_experiment.py
python chapters/02-time-invariant-linear-systems/simulations/07-ergodicity/test_experiment.py
```

## Results

The figure contains:

1. one long stochastic realization;
2. convergence of the sample mean;
3. sample covariance curves for several record lengths;
4. covariance RMSE as the record length increases.

![Ergodicity experiment](figures/ergodicity.png)

The numerical results are in
[results.json](results.json). The source data are documented in the
[dataset README](../../../../datasets/ch02/synthetic/ergodicity/README.md).
