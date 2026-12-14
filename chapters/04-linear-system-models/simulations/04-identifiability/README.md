# Simulation 04 — Local Identifiability

This experiment implements the local-identifiability idea in equations
(4.106)–(4.142) and Problem 4G.4.

For an OE model,

~~~math
G(q,\theta)=\frac{B(q,\theta)}{F(q,\theta)},
\qquad
H(q,\theta)=1.
~~~

The predictor gradient is evaluated on the unit circle:

~~~math
\Psi(z,\theta)
=\frac{\partial W(z,\theta)}{\partial\theta}.
~~~

The numerical Gram matrix is

~~~math
\Gamma_1(\theta)
=\frac{1}{2\pi}\int_{-\pi}^{\pi}
\Psi(e^{\mathrm{i}\omega},\theta)
\Psi^*(e^{\mathrm{i}\omega},\theta)\,d\omega.
~~~

The identifiable structure has no common numerator-denominator factor. The
second structure has a common factor $1+0.25q^{-1}$, so different coefficient
vectors represent the same transfer function.

## Outputs

- frequency responses of the base and common-factor descriptions;
- Gram-matrix eigenvalues;
- numerical sensitivity singular values;
- the nearly-null predictor-gradient direction.

## Reproduce

From the sysid/ repository root:

~~~bash
python datasets/ch04/synthetic/identifiability/generate_data.py
python chapters/04-models-of-linear-time-invariant-systems/simulations/04-identifiability/run_experiment.py
python chapters/04-models-of-linear-time-invariant-systems/simulations/04-identifiability/test_experiment.py
~~~

The experiment concerns structural identifiability. It does not claim that a
finite noisy dataset automatically identifies every parameter.
