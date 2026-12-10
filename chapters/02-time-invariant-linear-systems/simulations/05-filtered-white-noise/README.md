# Simulation 05 — Filtered White Noise

This experiment verifies the spectrum transformation for filtered white
noise, especially equation (2.70) of Ljung (1999).

## Model

White noise $e(k)$ with variance $\lambda_e$ is filtered through

```math
v(k)=H(q)e(k),
\qquad
H(q)=\frac{1}{1-0.7q^{-1}}.
```

The difference equation is

```math
v(k)=0.7v(k-1)+e(k).
```

For

```math
e(k)\sim\mathcal{N}(0,\lambda_e),
\qquad
\lambda_e=0.25,
```

equation (2.70) predicts

```math
\Phi_v(\omega)
=
\lambda_e\left\lvert H(e^{\mathrm{i}\omega})\right\rvert^2
=
\frac{0.25}
{\left\lvert1-0.7e^{-\mathrm{i}\omega}\right\rvert^2}.
```

The theoretical variance is

```math
\operatorname{var}(v)
=
\frac{\lambda_e}{1-0.7^2}
\approx 0.490196.
```

## Why averaging is used

A periodogram from one stochastic record is irregular. The experiment
therefore shows both the raw periodogram and an average of eight segment
periodograms. Averaging reduces variance and makes the theoretical spectral
shape easier to see; it does not change the underlying equation (2.70).

## Synthetic data

The source record uses $N=4096$ samples, a burn-in of $1000$ samples, and
random seed $42$. It is stored separately in
`datasets/ch02/synthetic/filtered-white-noise/`.

## Run the experiment

From the repository root:

```text
python datasets/ch02/synthetic/filtered-white-noise/generate_data.py
python chapters/02-time-invariant-linear-systems/simulations/05-filtered-white-noise/run_experiment.py
python chapters/02-time-invariant-linear-systems/simulations/05-filtered-white-noise/test_experiment.py
```

## Results

The figure contains:

1. the white-noise input and filtered output in the time domain;
2. the raw periodogram and theoretical spectrum;
3. the averaged periodogram and theoretical spectrum;
4. the ratio of estimated to theoretical spectrum.

![Filtered white noise experiment](figures/filtered-white-noise.png)

The machine-readable results are in
[results.json](results.json). The source data are documented in the
[dataset README](../../../../datasets/ch02/synthetic/filtered-white-noise/README.md).
