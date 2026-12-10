# Simulation 04 — Periodogram

This experiment illustrates the periodogram in equation (2.43) and the
spectral-line results for a sinusoid and a periodic signal in Chapter 2.

## Objectives

The experiment checks that:

1. the periodogram is the squared magnitude of the normalized finite Fourier
   transform;
2. a DFT-grid sinusoid produces two spectral lines at positive and negative
   frequency;
3. a finite record containing an integer number of periods produces spectral
   lines at the periodic harmonics;
4. the periodogram energy agrees with the time-domain energy through
   Parseval's relation.

## Periodogram convention

The finite Fourier transform is

```math
U_N(\omega)
=
\frac{1}{\sqrt{N}}
\sum_{t=1}^{N}u(t)e^{-\mathrm{i}\omega t}.
```

In the 1999 edition, equation (2.43) defines the periodogram as

```math
I_N(\omega)=\left\lvert U_N(\omega)\right\rvert^2.
```

There is no additional factor $1/N$ because the finite Fourier transform
already contains the factor $1/\sqrt{N}$.

## Synthetic data

The dataset contains two deterministic records:

- a sinusoid with amplitude $1.2$, DFT bin $r=20$, phase $0.15$, and
  $N=512$;
- a periodic signal with period $N_0=16$, repeated exactly $32$ times.

For the sinusoid, the theoretical periodogram peak is

```math
I_N(\omega_0)=\frac{A^2N}{4}
=\frac{1.2^2(512)}{4}
=184.32.
```

The source record is stored separately in
`datasets/ch02/synthetic/periodogram/`.

## Run the experiment

From the repository root:

```text
python datasets/ch02/synthetic/periodogram/generate_data.py
python chapters/02-time-invariant-linear-systems/simulations/04-periodogram/run_experiment.py
python chapters/02-time-invariant-linear-systems/simulations/04-periodogram/test_experiment.py
```

## Results

The figure contains:

1. the DFT-grid sinusoid;
2. its periodogram;
3. the periodic signal;
4. the periodogram of the periodic signal.

![Periodogram experiment](figures/periodogram.png)

The machine-readable results are in
[results.json](results.json). The source data are documented in the
[dataset README](../../../../datasets/ch02/synthetic/periodogram/README.md).
