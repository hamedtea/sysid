# Simulation 08 — MIMO Spectra

This experiment illustrates the multivariable system and spectral equations
(2.88)--(2.96) of Ljung (1999).

## Model

The two-input, two-output model is

```math
y(k)=G(q)u(k)+H(q)e(k),
```

with independent vector white-noise sources having covariance matrices
$\Lambda_u$ and $\Lambda_e$. The output spectrum is

```math
\Phi_y(\omega)
=
G(e^{\mathrm{i}\omega})\Lambda_uG(e^{-\mathrm{i}\omega})^{\mathsf T}
+
H(e^{\mathrm{i}\omega})\Lambda_eH(e^{-\mathrm{i}\omega})^{\mathsf T}.
```

For complex-valued frequency responses, the transpose operation is
equivalently the conjugate transpose:

```math
G(e^{-\mathrm{i}\omega})^{\mathsf T}
=
G(e^{\mathrm{i}\omega})^{\mathsf H}.
```

## Data and estimation

The synthetic system has two inputs and two outputs. The data generator uses
a burn-in period and a fixed random seed. The runner estimates the matrix
spectrum by averaging 16 segment cross-periodograms and compares it with the
matrix formula above.

The source record is stored separately in
`datasets/ch02/synthetic/mimo-spectra/`.

## Run the experiment

From the repository root:

```text
python datasets/ch02/synthetic/mimo-spectra/generate_data.py
python chapters/02-time-invariant-linear-systems/simulations/08-mimo-spectra/run_experiment.py
python chapters/02-time-invariant-linear-systems/simulations/08-mimo-spectra/test_experiment.py
```

## Results

The figure contains:

1. the two output channels;
2. diagonal output spectra;
3. the output cross-spectrum;
4. a heatmap of the theoretical spectral-density matrix at one frequency.

![MIMO spectra experiment](figures/mimo-spectra.png)

The numerical results are in
[results.json](results.json). The source data are documented in the
[dataset README](../../../../datasets/ch02/synthetic/mimo-spectra/README.md).
