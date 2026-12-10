# Simulation 06 — Finite-Record Filtering

This experiment illustrates Theorem 2.1 and equations (2.50)--(2.56) of
Ljung (1999). It compares the Fourier transform of a filtered finite record
with the product of the system frequency response and the input transform.

## Theorem being tested

For

```math
s(t)=G(q)w(t),
```

the theorem gives

```math
S_N(\omega)
=
G(e^{\mathrm{i}\omega})W_N(\omega)+R_N(\omega),
```

with the bound

```math
\left\lvert R_N(\omega)\right\rvert
<
\frac{2C_wC_G}{\sqrt{N}},
\qquad
C_G=\sum_{k=1}^{\infty}k\lvert g(k)\rvert.
```

## Synthetic system

The stable filter is

```math
G(q)=\frac{0.8q^{-1}}{1-0.6q^{-1}},
\qquad
C_G=\frac{0.8}{(1-0.6)^2}=5.
```

The bounded input is a sum of two sinusoids. A long prehistory is used to
create the output that would be observed if the system had already been
operating. A second output is generated with zero initial conditions using
only the finite record. Their difference displays the boundary effect.

## Run the experiment

From the repository root:

```text
python datasets/ch02/synthetic/finite-record-filtering/generate_data.py
python chapters/02-time-invariant-linear-systems/simulations/06-finite-record-filtering/run_experiment.py
python chapters/02-time-invariant-linear-systems/simulations/06-finite-record-filtering/test_experiment.py
```

## Results

The figure contains:

1. the bounded input and filtered output;
2. the output with prehistory versus the zero-initial finite-record output;
3. the observed Fourier remainder and the theorem bound;
4. the time-domain boundary difference.

![Finite-record filtering](figures/finite-record-filtering.png)

The numerical results are in
[results.json](results.json). The source data are documented in the
[dataset README](../../../../datasets/ch02/synthetic/finite-record-filtering/README.md).
