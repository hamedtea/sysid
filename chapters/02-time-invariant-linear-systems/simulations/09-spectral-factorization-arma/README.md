# Simulation 09 — Spectral Factorization and ARMA

This experiment illustrates spectral factorization and ARMA representations
in equations (2.84)--(2.87) of Ljung (1999).

## ARMA model

The generated process satisfies

```math
v(k)-0.6v(k-1)=e(k)+0.4e(k-1),
```

so that

```math
A(q)=1-0.6q^{-1},
\qquad
C(q)=1+0.4q^{-1},
\qquad
H(q)=\frac{C(q)}{A(q)}.
```

For white noise with variance $\lambda_e=0.25$, the spectrum factors as

```math
\Phi_v(\omega)
=
\lambda_e
\left\lvert
\frac{C(e^{\mathrm{i}\omega})}
     {A(e^{\mathrm{i}\omega})}
\right\rvert^2.
```

The pole is $0.6$ and the zero is $-0.4$; both lie inside the unit circle.
Thus, the factor is stable and inversely stable.

## Run the experiment

From the repository root:

```text
python datasets/ch02/synthetic/spectral-factorization-arma/generate_data.py
python chapters/02-time-invariant-linear-systems/simulations/09-spectral-factorization-arma/run_experiment.py
python chapters/02-time-invariant-linear-systems/simulations/09-spectral-factorization-arma/test_experiment.py
```

## Results

The figure contains:

1. the white-noise input and ARMA output;
2. the theoretical spectrum and averaged periodogram;
3. the numerator, denominator, and complete spectral factors;
4. pole-zero locations relative to the unit circle.

![Spectral factorization and ARMA](figures/spectral-factorization-arma.png)

The numerical results are in
[results.json](results.json). The source data are documented in the
[dataset README](../../../../datasets/ch02/synthetic/spectral-factorization-arma/README.md).
