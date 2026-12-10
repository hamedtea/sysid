# Simulation 03 — DFT and Parseval

This experiment verifies the finite Fourier transform, the inverse DFT, and
Parseval's relation in equations (2.37)--(2.44) of Ljung (1999).

## Objectives

The experiment checks that:

1. the normalized finite Fourier transform gives the DFT coefficients;
2. the inverse DFT reconstructs the finite record;
3. the roots-of-unity DFT grid separates the selected components;
4. the signal energy is unchanged by the DFT transformation.

## DFT convention

For a record $u(1),\ldots,u(N)$, the book defines

```math
U_N(\omega)
=
\frac{1}{\sqrt{N}}
\sum_{t=1}^{N}u(t)e^{-\mathrm{i}\omega t}.
```

At $\omega_k=2\pi k/N$, the inverse DFT is

```math
u(t)
=
\frac{1}{\sqrt{N}}
\sum_{k=1}^{N}
U_N(\omega_k)e^{\mathrm{i}\omega_k t}.
```

Parseval's relation is

```math
\sum_{t=1}^{N}\lvert u(t)\rvert^2
=
\sum_{k=1}^{N}
\left\lvert
U_N\left(\frac{2\pi k}{N}\right)
\right\rvert^2.
```

The implementation uses the same normalization:

```text
U = np.fft.fft(u) / np.sqrt(N)
u_reconstructed = np.fft.ifft(U * np.sqrt(N))
```

## Synthetic data

The finite record is a deterministic sum of three DFT-grid components:

```math
u(k)
=
\cos\left(\frac{2\pi(17)k}{N}\right)
+
0.6\sin\left(\frac{2\pi(61)k}{N}\right)
+
0.3\cos\left(\frac{2\pi(89)k}{N}+0.2\right),
\qquad N=256.
```

The source record is stored separately in
`datasets/ch02/synthetic/dft-and-parseval/`.

## Run the experiment

From the repository root:

```text
python datasets/ch02/synthetic/dft-and-parseval/generate_data.py
python chapters/02-time-invariant-linear-systems/simulations/03-dft-and-parseval/run_experiment.py
python chapters/02-time-invariant-linear-systems/simulations/03-dft-and-parseval/test_experiment.py
```

The runner loads the source data, computes the normalized DFT, reconstructs
the signal, verifies Parseval's identity, and saves the figure and
`results.json`.

## Results

The figure contains:

1. the finite time-domain record;
2. the two-sided DFT magnitude;
3. the inverse-DFT reconstruction;
4. a time-domain versus DFT-domain energy comparison.

![DFT and Parseval experiment](figures/dft-and-parseval.png)

The machine-readable results are in
[results.json](results.json). The source data are documented in the
[dataset README](../../../../datasets/ch02/synthetic/dft-and-parseval/README.md).

The expected Parseval and reconstruction errors are at floating-point
round-off level.
